"""Conector GTFS com um feed sintético pequeno."""
import zipfile

import geopandas as gpd
import pytest
from shapely.geometry import box

from coletor import fetch, gtfs, pipeline
from coletor.config import Config

STOPS = """stop_id,stop_name,stop_lat,stop_lon,location_type
1,Parada A,-23.60,-46.60,0
2,Parada B,-23.61,-46.61,
3,Estação,-23.62,-46.62,1
4,Sem coordenada,,-46.63,0
5,Fora,-23.60,-46.20,0
"""
SHAPES = """shape_id,shape_pt_lat,shape_pt_lon,shape_pt_sequence
s1,-23.60,-46.60,2
s1,-23.60,-46.70,1
s1,-23.60,-46.65,3
s2,-23.55,-46.55,1
s3,-23.50,-46.90,1
s3,-23.50,-46.50,2
"""
TRIPS = """route_id,service_id,trip_id,trip_headsign,direction_id,shape_id
r1,U,t1,Centro,0,s1
r1,U,t2,Centro,0,s1
r2,U,t3,Bairro,1,s3
"""
ROUTES = """route_id,agency_id,route_short_name,route_long_name,route_type
r1,1,100-10,Centro - Bairro,3
r2,1,200-10,Linha que sai da cidade,3
"""


def _feed(caminho, sem=()):
    with zipfile.ZipFile(caminho, "w") as z:
        for nome, conteudo in (("stops.txt", STOPS), ("shapes.txt", SHAPES), ("trips.txt", TRIPS),
                               ("routes.txt", ROUTES)):
            if nome not in sem:
                z.writestr(nome, "﻿" + conteudo)
    return caminho


def test_paradas_ignoram_estacoes_e_coordenadas_ruins(tmp_path):
    p = gtfs.ler(_feed(tmp_path / "g.zip"), "stops.txt")
    assert sorted(p["stop_id"]) == ["1", "2", "5"]
    assert p.crs.to_epsg() == 4326 and "stop_lat" not in p.columns


def test_trajetos_ordenados_e_com_dados_da_linha(tmp_path):
    t = gtfs.ler(_feed(tmp_path / "g.zip"), "shapes.txt").set_index("shape_id")
    assert list(t.index) == ["s1", "s3"]  # s2 tem um ponto só
    assert list(t.loc["s1"].geometry.coords) == [(-46.70, -23.60), (-46.60, -23.60), (-46.65, -23.60)]
    assert t.loc["s1", "route_short_name"] == "100-10" and t.loc["s3", "trip_headsign"] == "Bairro"


def test_feed_incompleto(tmp_path):
    with pytest.raises(fetch.ErroFonte, match="stops.txt"):
        gtfs.ler(_feed(tmp_path / "g.zip", sem=("stops.txt",)), "stops.txt")
    # sem trips e routes ainda dá para montar os trajetos
    t = gtfs.ler(_feed(tmp_path / "h.zip", sem=("trips.txt", "routes.txt")), "shapes.txt")
    assert list(t.columns) == ["shape_id", "geometry"]


def test_data_do_feed_vem_dos_arquivos_do_zip(tmp_path):
    caminho = tmp_path / "g.zip"
    with zipfile.ZipFile(caminho, "w") as z:
        z.writestr(zipfile.ZipInfo("stops.txt", date_time=(2026, 11, 18, 11, 54, 0)), STOPS)
        z.writestr(zipfile.ZipInfo("shapes.txt", date_time=(2026, 11, 18, 12, 18, 0)), SHAPES)
        z.writestr(zipfile.ZipInfo("agency.txt", date_time=(2026, 10, 1, 0, 0, 0)), "agency_id\n1\n")
    assert gtfs.data_do_feed(caminho) == "2026-11-18"


def test_espelho_usado_quando_a_url_oficial_falha(tmp_path, monkeypatch):
    feed = _feed(tmp_path / "feed.zip").read_bytes()
    chamadas = []

    def baixar(url, destino, **kw):
        chamadas.append(url)
        if "oficial" in url:
            raise fetch.ErroPedido(f"download {url}: HTTP 403")
        destino.write_bytes(feed)
        return {"sha256": "x", "last_modified": None}

    monkeypatch.setattr(fetch, "baixar_arquivo", baixar)
    camada = {"id": "p", "tipo_acesso": "gtfs", "url": "http://oficial/gtfs", "url_espelho": "http://espelho/gtfs.zip"}
    info = pipeline._baixar(camada, tmp_path / "gtfs.zip")
    assert chamadas == ["http://oficial/gtfs", "http://espelho/gtfs.zip"] and info["espelho"] is True

    camada.pop("url_espelho")
    with pytest.raises(fetch.ErroFonte, match="403"):
        pipeline._baixar(camada, tmp_path / "gtfs.zip")


def test_download_que_nao_e_zip_e_recusado(tmp_path, monkeypatch):
    def baixar(url, destino, **kw):
        destino.write_bytes(b"<html>bloqueado</html>")
        return {"sha256": "x"}

    monkeypatch.setattr(fetch, "baixar_arquivo", baixar)
    with pytest.raises(fetch.ErroFonte, match="não é ZIP"):
        pipeline._baixar({"id": "p", "tipo_acesso": "gtfs", "url": "http://oficial/gtfs"}, tmp_path / "g.zip")


def test_pipeline_gtfs_recorta_pelo_limite(tmp_path, monkeypatch):
    gpd.GeoDataFrame({"CD_MUN": ["3550308"]}, geometry=[box(-46.8, -23.9, -46.4, -23.4)], crs=4674) \
        .to_file(tmp_path / "mun.gpkg", driver="GPKG")
    feed = _feed(tmp_path / "feed.zip").read_bytes()

    def baixar(url, destino, **kw):
        destino.write_bytes(feed)
        return {"sha256": "abc", "last_modified": None}

    monkeypatch.setattr(fetch, "baixar_arquivo", baixar)
    projeto = {"codigo_ibge": "3550308", "crs_final": 31983, "schema_pg": "sp_teste", "municipio": "São Paulo",
               "workspace_geoserver": "ws", "datastore_geoserver": "ds", "tolerancia_borda_m": 100}
    fontes = {"ibge": {"orgao": "IBGE"}, "sptrans": {"orgao": "SPTrans"}}
    base = {"ativa": True, "fonte": "sptrans", "tipo_acesso": "gtfs", "url": "http://oficial/gtfs",
            "cobertura_fonte": "ampla", "verificacao": "teste"}
    camadas = [
        {"id": "limite_municipal", "ativa": True, "papel": "limite", "fonte": "ibge", "titulo": "L",
         "tipo_acesso": "arquivo_local", "caminho": str(tmp_path / "mun.gpkg"), "geometria": "poligono",
         "cobertura_fonte": "ampla"},
        {**base, "id": "paradas", "titulo": "P", "gtfs_arquivo": "stops.txt", "geometria": "ponto"},
        {**base, "id": "trajetos", "titulo": "T", "gtfs_arquivo": "shapes.txt", "geometria": "linha"},
    ]
    cfg = Config({"projeto": projeto, "fontes": fontes, "camadas": camadas})
    env = {"dir_logs": str(tmp_path / "logs"), "dir_catalogo": str(tmp_path / "cat")}
    for id_ in ("limite_municipal", "paradas", "trajetos"):
        r = pipeline.executar(cfg, id_, env=env, dir_dados=tmp_path / "dados")
        assert r.status == "ok", r.erro
    assert r.estatisticas["recorte"]["geometrias_alteradas"] == 1  # s3 sai da cidade e é cortado
    paradas = gpd.read_file(tmp_path / "dados" / "processado" / "paradas.gpkg")
    assert sorted(paradas["stop_id"]) == ["1", "2"]  # a parada 5 fica no município vizinho
