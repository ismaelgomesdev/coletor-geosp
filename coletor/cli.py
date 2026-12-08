"""Linha de comando (python -m coletor <comando>)."""
from __future__ import annotations

import argparse
import json
import logging
import sys
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler
from pathlib import Path

import geopandas as gpd

from . import catalogo, fetch, geo, pipeline, postgis
from .config import ErroConfig, ambiente, carregar, carregar_env
from .estilos import gerar_sld
from .geoserver import ErroGeoServer, GeoServerClient


def _logging(dir_logs: str, verboso: bool) -> None:
    Path(dir_logs).mkdir(parents=True, exist_ok=True)
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s")
    raiz = logging.getLogger()
    raiz.setLevel(logging.DEBUG if verboso else logging.INFO)
    if raiz.handlers:
        return
    console = logging.StreamHandler()
    console.setFormatter(fmt)
    arquivo = RotatingFileHandler(Path(dir_logs) / "coletor.log", maxBytes=2_000_000, backupCount=5, encoding="utf-8")
    arquivo.setFormatter(fmt)
    raiz.addHandler(console)
    raiz.addHandler(arquivo)


def _gs(env) -> GeoServerClient:
    return GeoServerClient(env["gs_url"], env["gs_user"], env["gs_password"])


def cmd_fontes(cfg, args, env) -> int:
    print(f"{'id':22} {'ativa':6} {'fonte':9} {'acesso':14} {'verificação':20} título")
    for c in cfg.camadas:
        print(f"{c['id']:22} {'sim' if c.get('ativa') else 'não':6} {c['fonte']:9} {c['tipo_acesso']:14} "
              f"{c.get('verificacao', '-'):20} {c.get('titulo', '')}")
    return 0


def cmd_descobrir(cfg, args, env) -> int:
    url = cfg.fontes["geosampa"]["wfs"]
    itens = fetch.descobrir_wfs(url)
    filtro = (args.filtro or "").lower()
    achados = [i for i in itens if filtro in i["type_name"].lower() or filtro in i["titulo"].lower()]
    for i in achados:
        print(f"{i['type_name']:60} {i['titulo']}")
    print(f"\n{len(achados)} de {len(itens)} camadas", file=sys.stderr)
    return 0


def cmd_inspecionar(cfg, args, env) -> int:
    gdf = gpd.read_file(args.arquivo, engine="pyogrio")
    print(f"registros: {len(gdf)}\nCRS: {gdf.crs}\ntipos: {sorted(set(gdf.geom_type.dropna()))}")
    print("colunas:", ", ".join(map(str, gdf.columns)))
    print(gdf.drop(columns=gdf.geometry.name).head(5).to_string())
    return 0


def cmd_ambiente(cfg, args, env) -> int:
    ok = True
    try:
        engine = postgis.criar_engine(env)
        if args.preparar:
            postgis.preparar_banco(engine, cfg.projeto["schema_pg"])
            if env["gs_pg_user"] != env["pg_user"]:
                if postgis.conceder_leitura(engine, cfg.projeto["schema_pg"], env["gs_pg_user"]):
                    print(f"SELECT concedido a {env['gs_pg_user']}")
                else:
                    print(f"aviso: o usuário {env['gs_pg_user']} não existe no banco, crie antes de publicar")
        print("PostgreSQL/PostGIS:", postgis.validar_ambiente(engine))
    except Exception as exc:
        ok = False
        print(f"PostgreSQL/PostGIS: FALHA, {exc}")
    try:
        gs = _gs(env)
        print("GeoServer:", gs.versao(), "em", env["gs_url"])
        if args.preparar:
            gs.garantir_workspace(cfg.projeto["workspace_geoserver"])
            gs.garantir_datastore(cfg.projeto["workspace_geoserver"], cfg.projeto["datastore_geoserver"],
                                  host=env["gs_pg_host"], porta=env["gs_pg_port"], banco=env["pg_db"],
                                  usuario=env["gs_pg_user"], senha=env["gs_pg_password"], schema=cfg.projeto["schema_pg"])
            print("workspace e datastore garantidos")
    except ErroGeoServer as exc:
        ok = False
        print(f"GeoServer: FALHA, {exc}")
    return 0 if ok else 1


def cmd_executar(cfg, args, env) -> int:
    ids = [c["id"] for c in cfg.ativas()] if args.todas else args.camadas
    if not ids:
        print("informe camadas ou use --todas", file=sys.stderr)
        return 2
    # as outras camadas dependem do limite, então ele roda primeiro
    lim = cfg.limite()
    if lim and lim["id"] in ids:
        ids = [lim["id"]] + [i for i in ids if i != lim["id"]]
    engine = None if args.sem_banco else postgis.criar_engine(env)
    if engine is not None:
        postgis.preparar_banco(engine, cfg.projeto["schema_pg"])
    gs = None if (args.sem_banco or args.sem_publicar) else _gs(env)
    falhas = 0
    for id_ in ids:
        r = pipeline.executar(cfg, id_, env=env, dir_dados=Path(env["dir_dados"]), engine=engine, gs=gs,
                              so_se_mudou=args.so_se_mudou)
        if r.status == "sem_mudanca":
            print(f"[IGUAL] {id_}: fonte sem mudança desde a última coleta, camada mantida")
            continue
        marca = "OK   " if r.status == "ok" else "FALHA"
        print(f"[{marca}] {id_}: {r.estatisticas.get('registros_final', '-')} registros"
              + (f" | etapa {r.etapa_falha}: {r.erro}" if r.erro else "")
              + (f" | serviços {r.servicos}" if r.servicos else ""))
        falhas += r.status != "ok"
    return 1 if falhas else 0


def cmd_publicar(cfg, args, env) -> int:
    """Publica no GeoServer o que já está no PostGIS, sem baixar nada (ex.: depois de restaurar um dump)."""
    schema = cfg.projeto["schema_pg"]
    ws, ds = cfg.projeto["workspace_geoserver"], cfg.projeto["datastore_geoserver"]
    engine = postgis.criar_engine(env)
    if env["gs_pg_user"] != env["pg_user"] and not postgis.conceder_leitura(engine, schema, env["gs_pg_user"]):
        print(f"aviso: o usuário {env['gs_pg_user']} não existe no banco")
    gs = _gs(env)
    gs.garantir_workspace(ws)
    gs.garantir_datastore(ws, ds, host=env["gs_pg_host"], porta=env["gs_pg_port"], banco=env["pg_db"],
                          usuario=env["gs_pg_user"], senha=env["gs_pg_password"], schema=schema)
    falhas = 0
    for c in cfg.ativas():
        id_ = c["id"]
        if not postgis.tabela_existe(engine, schema, id_):
            print(f"[FALHA] {id_}: tabela não existe no banco")
            falhas += 1
            continue
        estilo = f"{id_}_estilo"
        gs.garantir_estilo(ws, estilo, gerar_sld(estilo, c["titulo"], c["geometria"], c.get("estilo")))
        gs.publicar_camada(ws, ds, nome=id_, tabela=id_, titulo=c["titulo"],
                           descricao=c.get("descricao") or c["titulo"], srs=int(cfg.projeto["crs_final"]),
                           estilo=estilo, palavras_chave=["São Paulo", c["fonte"], "dados abertos"])
        total = gs.contar_feicoes(ws, id_)
        print(f"[{'OK   ' if total else 'FALHA'}] {id_}: {total} feições no WFS")
        falhas += not total
    return 1 if falhas else 0


def cmd_restaurar(cfg, args, env) -> int:
    camada = cfg.camada(args.camada)
    schema = cfg.projeto["schema_pg"]
    engine = postgis.criar_engine(env)
    inicio = datetime.now(timezone.utc)
    r = postgis.restaurar_anterior(engine, schema, camada["id"])
    print(f"{schema}.{camada['id']} restaurada: {r['registros_publicados']} registros publicados, "
          f"{r['registros_anterior']} guardados em {camada['id']}__anterior")
    postgis.registrar_coleta(engine, camada=camada["id"], inicio=inicio, status="restaurada",
                             final=r["registros_publicados"], mensagem="versão anterior restaurada à mão")
    with open(Path(env["dir_logs"]) / "operacoes.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"camada": camada["id"], "status": "restaurada", "inicio": inicio.isoformat(timespec="seconds"),
                            **r}, ensure_ascii=False) + "\n")
    if args.sem_publicar:
        return 0
    # o GeoServer lê a tabela pelo nome, só falta recalcular a extensão
    ws, ds = cfg.projeto["workspace_geoserver"], cfg.projeto["datastore_geoserver"]
    gs = _gs(env)
    gs.publicar_camada(ws, ds, nome=camada["id"], tabela=camada["id"], titulo=camada["titulo"],
                       descricao=camada.get("descricao") or camada["titulo"], srs=int(cfg.projeto["crs_final"]),
                       estilo=f"{camada['id']}_estilo")
    print("extensão recalculada no GeoServer")
    return 0


def cmd_auditar(cfg, args, env) -> int:
    """Confere todas as camadas ativas no banco e no GeoServer e grava o resultado em logs/."""
    schema = cfg.projeto["schema_pg"]
    ws = cfg.projeto["workspace_geoserver"]
    srid = int(cfg.projeto["crs_final"])
    tol = float(cfg.projeto.get("tolerancia_borda_m", 100))
    lim = cfg.limite()
    engine = postgis.criar_engine(env)
    gs = None if args.sem_geoserver else _gs(env)
    linhas, problemas = [], 0
    print(f"{'camada':24} {'fonte':9} {'registros':>9} {'srid':>6} {'inválidas':>9} {'fora':>5} "
          f"{'wfs':>9} {'wms':>4}")
    for c in cfg.ativas():
        id_ = c["id"]
        if not postgis.tabela_existe(engine, schema, id_):
            print(f"{id_:24} tabela não existe")
            problemas += 1
            continue
        limite = None if (lim is None or id_ == lim["id"]) else lim["id"]
        a = postgis.auditar_tabela(engine, schema, id_, limite=limite, tolerancia_m=tol)
        a.update({"camada": id_, "fonte": c["fonte"]})
        if gs is not None:
            arq = Path(env["dir_dados"]) / "processado" / f"{id_}.gpkg"
            bbox = tuple(gpd.read_file(arq, engine="pyogrio").total_bounds) if arq.is_file() else None
            a["wfs_total"] = gs.contar_feicoes(ws, id_)
            a["servicos"] = gs.verificar_servicos(ws, id_, bbox, srid) if bbox else {}
        ok = (a["srid"] == srid and a["invalidas"] == 0 and not a["fora_do_limite"]
              and (gs is None or (a["wfs_total"] == a["registros"] and a["servicos"].get("wms"))))
        a["ok"] = ok
        problemas += not ok
        linhas.append(a)
        wfs = "-" if gs is None else f"{a['wfs_total']}"
        wms = "-" if gs is None else ("sim" if a["servicos"].get("wms") else "não")
        print(f"{id_:24} {c['fonte']:9} {a['registros']:>9} {a['srid']:>6} {a['invalidas']:>9} "
              f"{a['fora_do_limite'] if a['fora_do_limite'] is not None else '-':>5} {wfs:>9} {wms:>4}"
              + ("" if ok else "  <- PROBLEMA"))
    fontes = sorted({l["fonte"] for l in linhas})
    print(f"\n{len(linhas)} camadas no banco, {len(fontes)} fontes ({', '.join(fontes)}), {problemas} com problema")
    destino = Path(env["dir_logs"]) / f"auditoria_{datetime.now():%Y%m%d_%H%M}.json"
    destino.write_text(json.dumps({"data": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                   "tolerancia_m": tol, "camadas": linhas}, ensure_ascii=False, indent=2,
                                  default=str), encoding="utf-8")
    print(f"resultado gravado em {destino}")
    return 1 if problemas else 0


def cmd_verificar(cfg, args, env) -> int:
    gs = _gs(env)
    ws = cfg.projeto["workspace_geoserver"]
    arq = Path(env["dir_dados"]) / "processado" / f"{args.camada}.gpkg"
    bbox = tuple(gpd.read_file(arq, engine="pyogrio").total_bounds)
    r = gs.verificar_servicos(ws, args.camada, bbox, int(cfg.projeto["crs_final"]))
    print(r)
    return 0 if r.get("wms") and r.get("wfs") else 1


def cmd_catalogo(cfg, args, env) -> int:
    regs = catalogo.carregar_registros(Path(env["dir_catalogo"]))
    if not regs:
        print("catálogo vazio: execute ao menos uma camada", file=sys.stderr)
        return 1
    d = Path(env["dir_catalogo"])
    print(catalogo.exportar_csv(regs, d / "catalogo_metadados.csv"))
    print(catalogo.exportar_markdown(regs, d / "catalogo_metadados.md"))
    return 0


def construir_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="coletor", description="Coletor de dados geoespaciais do município de São Paulo")
    p.add_argument("--config", help="caminho do fontes.yaml (padrão: config/fontes.yaml)")
    p.add_argument("-v", "--verboso", action="store_true")
    sp = p.add_subparsers(dest="comando", required=True)
    sp.add_parser("fontes", help="lista as camadas do fontes.yaml").set_defaults(f=cmd_fontes)
    d = sp.add_parser("descobrir", help="lista os typeNames do WFS do GeoSampa")
    d.add_argument("--filtro", help="texto para filtrar nome/título")
    d.set_defaults(f=cmd_descobrir)
    i = sp.add_parser("inspecionar", help="mostra CRS e colunas de um arquivo vetorial")
    i.add_argument("arquivo")
    i.set_defaults(f=cmd_inspecionar)
    a = sp.add_parser("ambiente", help="valida PostGIS e GeoServer")
    a.add_argument("--preparar", action="store_true", help="cria schemas, permissões, workspace e datastore")
    a.set_defaults(f=cmd_ambiente)
    e = sp.add_parser("executar", help="coleta, trata, carrega e publica")
    e.add_argument("camadas", nargs="*")
    e.add_argument("--todas", action="store_true", help="todas as camadas ativas")
    e.add_argument("--sem-banco", action="store_true", help="só baixa, trata e grava o GeoPackage")
    e.add_argument("--sem-publicar", action="store_true", help="carrega no PostGIS e não publica")
    e.add_argument("--so-se-mudou", action="store_true",
                   help="pula a camada se a fonte tem o mesmo hash da última coleta bem-sucedida")
    e.set_defaults(f=cmd_executar)
    sp.add_parser("publicar", help="publica no GeoServer as camadas que já estão no PostGIS").set_defaults(f=cmd_publicar)
    r = sp.add_parser("restaurar",help="volta a versão anterior de uma camada (<camada>__anterior)")
    r.add_argument("camada")
    r.add_argument("--sem-publicar", action="store_true", help="só troca as tabelas, sem chamar o GeoServer")
    r.set_defaults(f=cmd_restaurar)
    au = sp.add_parser("auditar", help="confere todas as camadas ativas no PostGIS e no GeoServer")
    au.add_argument("--sem-geoserver", action="store_true", help="só confere o banco")
    au.set_defaults(f=cmd_auditar)
    v = sp.add_parser("verificar", help="testa WMS e WFS de uma camada publicada")
    v.add_argument("camada")
    v.set_defaults(f=cmd_verificar)
    sp.add_parser("catalogo", help="exporta o catálogo em CSV e Markdown").set_defaults(f=cmd_catalogo)
    return p


def main(argv: list[str] | None = None) -> int:
    carregar_env()
    args = construir_parser().parse_args(argv)
    env = ambiente()
    _logging(env["dir_logs"], args.verboso)
    try:
        cfg = carregar(args.config)
        return args.f(cfg, args, env)
    except (ErroConfig, fetch.ErroFonte, geo.ErroGeo, postgis.ErroCarga, ErroGeoServer, pipeline.ErroPipeline) as exc:
        logging.getLogger("coletor").error("%s", exc)
        return 1
