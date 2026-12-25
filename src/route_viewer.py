"""Visualisasi rute truk sampah hasil OR-Tools."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cvrp_ortools import solve_cvrp

ROOT = Path(__file__).resolve().parents[1]
COLORS = ["#1565c0", "#2e7d32", "#ef6c00", "#6a1b9a", "#c62828"]


def view_routes(out=ROOT / "rute_sampah.png"):
    res = solve_cvrp()
    nodes = res["nodes"]
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.scatter(nodes["lon"], nodes["lat"], s=60, c="#546e7a", zorder=3, label="TPS")
    ax.scatter(nodes.loc[0, "lon"], nodes.loc[0, "lat"], marker="*", s=260, c="black", zorder=4, label="Depot")
    for k, r in enumerate(res["routes"]):
        seq = r["rute_idx"]
        ax.plot(nodes.loc[seq, "lon"], nodes.loc[seq, "lat"], "-o", color=COLORS[k % len(COLORS)], lw=2,
                label=f"Truk {r['truk']} ({r['jarak_km']} km)")
    for _, n in nodes.iterrows():
        ax.annotate(n["name"], (n["lon"], n["lat"]), textcoords="offset points", xytext=(5, 4), fontsize=8)
    ax.set_title(f"Rute CVRP truk sampah - total {res['total_km']} km")
    ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, res


if __name__ == "__main__":
    out, res = view_routes()
    print("total jarak (km):", res["total_km"])
    print("gambar:", out)
