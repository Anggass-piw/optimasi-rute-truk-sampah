"""Perhitungan jarak antar titik (haversine) dengan fallback tanpa layanan eksternal."""
import json
import math
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def load_data():
    tps = pd.read_csv(ROOT / "data/tps_locations.csv")
    cfg = json.loads((ROOT / "data/truck_capacity.json").read_text())
    return tps, cfg


def build_nodes(tps=None, cfg=None):
    if tps is None or cfg is None:
        tps, cfg = load_data()
    depot = pd.DataFrame([{"tps_id": "DEPOT", "name": cfg["depot"]["name"], "lat": cfg["depot"]["lat"],
                           "lon": cfg["depot"]["lon"], "waste_ton": 0.0}])
    return pd.concat([depot, tps], ignore_index=True)


def distance_matrix(nodes):
    lat, lon = nodes["lat"].to_numpy(), nodes["lon"].to_numpy()
    n = len(nodes)
    D = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            D[i, j] = D[j, i] = haversine(lat[i], lon[i], lat[j], lon[j])
    return np.round(D, 3)


def osrm_or_haversine_duration(distance_km, speed_kmh=25.0):
    """Perkiraan waktu tempuh; dapat diganti panggilan OSRM Table API di produksi."""
    return distance_km / speed_kmh * 60.0


if __name__ == "__main__":
    tps, cfg = load_data()
    nodes = build_nodes(tps, cfg)
    D = distance_matrix(nodes)
    print("node:", len(nodes), "| matriks:", D.shape, "| maks (km):", D.max())
