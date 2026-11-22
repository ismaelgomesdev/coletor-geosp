"""Leitura do GTFS estático: stops.txt vira pontos e shapes.txt vira linhas."""
from __future__ import annotations

import zipfile
from pathlib import Path, PurePosixPath

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely

from .fetch import ErroFonte

CRS_GTFS = 4326


def _tabela(z: zipfile.ZipFile, nome: str, obrigatoria: bool = True) -> pd.DataFrame | None:
    nomes = {PurePosixPath(n).name: n for n in z.namelist()}
    if nome not in nomes:
        if obrigatoria:
            raise ErroFonte(f"GTFS sem {nome}")
        return None
    with z.open(nomes[nome]) as f:
        return pd.read_csv(f, dtype=str, encoding="utf-8-sig", keep_default_na=False, na_values=[""])


def _exigir(df: pd.DataFrame, colunas: list[str], arquivo: str) -> None:
    faltando = [c for c in colunas if c not in df.columns]
    if faltando:
        raise ErroFonte(f"{arquivo} sem as colunas {faltando}")


def _coordenadas(df: pd.DataFrame, col_lat: str, col_lon: str) -> tuple[pd.Series, pd.Series, pd.Series]:
    lat = pd.to_numeric(df[col_lat], errors="coerce")
    lon = pd.to_numeric(df[col_lon], errors="coerce")
    ok = lat.between(-90, 90) & lon.between(-180, 180)
    return lat, lon, ok


def ler_paradas(caminho: Path | str) -> gpd.GeoDataFrame:
    with zipfile.ZipFile(caminho) as z:
        stops = _tabela(z, "stops.txt")
    _exigir(stops, ["stop_id", "stop_lat", "stop_lon"], "stops.txt")
    lat, lon, ok = _coordenadas(stops, "stop_lat", "stop_lon")
    # location_type vazio ou 0 é parada; estações e entradas ficam de fora
    if "location_type" in stops.columns:
        ok &= stops["location_type"].fillna("0").isin(["0", ""])
    attrs = stops[ok].drop(columns=["stop_lat", "stop_lon"]).reset_index(drop=True)
    geom = gpd.points_from_xy(lon[ok], lat[ok])
    return gpd.GeoDataFrame(attrs, geometry=geom, crs=CRS_GTFS)


def ler_trajetos(caminho: Path | str) -> gpd.GeoDataFrame:
    with zipfile.ZipFile(caminho) as z:
        shapes = _tabela(z, "shapes.txt")
        trips = _tabela(z, "trips.txt", obrigatoria=False)
        routes = _tabela(z, "routes.txt", obrigatoria=False)
    _exigir(shapes, ["shape_id", "shape_pt_lat", "shape_pt_lon", "shape_pt_sequence"], "shapes.txt")
    lat, lon, ok = _coordenadas(shapes, "shape_pt_lat", "shape_pt_lon")
    pts = pd.DataFrame({
        "shape_id": shapes["shape_id"], "lat": lat, "lon": lon,
        "seq": pd.to_numeric(shapes["shape_pt_sequence"], errors="coerce"),
    })[ok & shapes["shape_pt_sequence"].notna()]
    pts = pts.sort_values(["shape_id", "seq"], kind="stable")

    # uma linha precisa de pelo menos dois pontos
    pts = pts[pts.groupby("shape_id")["shape_id"].transform("size") >= 2]
    if pts.empty:
        raise ErroFonte("shapes.txt sem nenhum trajeto com dois pontos ou mais")
    codigos, ids = pd.factorize(pts["shape_id"], sort=False)
    geoms = shapely.linestrings(pts[["lon", "lat"]].to_numpy(), indices=codigos)
    df = pd.DataFrame({"shape_id": np.asarray(ids)})

    if trips is not None and "shape_id" in trips.columns:
        cols = [c for c in ("shape_id", "route_id", "trip_headsign", "direction_id") if c in trips.columns]
        df = df.merge(trips[cols].drop_duplicates("shape_id"), on="shape_id", how="left")
        if routes is not None and "route_id" in df.columns and "route_id" in routes.columns:
            cols = [c for c in ("route_id", "route_short_name", "route_long_name", "route_type", "route_color")
                    if c in routes.columns]
            df = df.merge(routes[cols].drop_duplicates("route_id"), on="route_id", how="left")
    return gpd.GeoDataFrame(df, geometry=list(geoms), crs=CRS_GTFS)


def data_do_feed(caminho: Path | str) -> str | None:
    """Data em que os arquivos do feed foram gerados (a mais recente dentro do ZIP).

    O servidor da SPTrans manda Last-Modified com a hora do pedido, que não diz nada.
    """
    with zipfile.ZipFile(caminho) as z:
        datas = [i.date_time for i in z.infolist() if i.filename.endswith(".txt")]
    if not datas:
        return None
    a, m, d = max(datas)[:3]
    return f"{a:04d}-{m:02d}-{d:02d}"


LEITORES = {"stops.txt": ler_paradas, "shapes.txt": ler_trajetos}


def ler(caminho: Path | str, arquivo: str) -> gpd.GeoDataFrame:
    if arquivo not in LEITORES:
        raise ErroFonte(f"arquivo GTFS não suportado: {arquivo} (use {', '.join(LEITORES)})")
    return LEITORES[arquivo](caminho)
