"""CVRP pengangkutan sampah dengan Google OR-Tools."""
from ortools.constraint_solver import routing_enums_pb2, pywrapcp
from distance_api import load_data, build_nodes, distance_matrix


def solve_cvrp(capacity_ton=None, n_vehicles=None, time_limit_s=3, verbose=False):
    tps, cfg = load_data()
    nodes = build_nodes(tps, cfg)
    cap = capacity_ton or cfg["capacity_ton"]
    n_veh = n_vehicles or cfg["n_trucks"]
    D = distance_matrix(nodes)
    Dm = (D * 1000).astype(int)  # meter (integer)
    manager = pywrapcp.RoutingIndexManager(len(nodes), n_veh, 0)
    routing = pywrapcp.RoutingModel(manager)

    def dist_cb(i, j):
        return int(Dm[manager.IndexToNode(i), manager.IndexToNode(j)])

    transit = routing.RegisterTransitCallback(dist_cb)
    routing.SetArcCostEvaluatorOfAllVehicles(transit)
    demands = (nodes["waste_ton"].to_numpy() * 100).astype(int)

    def demand_cb(i):
        return int(demands[manager.IndexToNode(i)])

    didx = routing.RegisterUnaryTransitCallback(demand_cb)
    routing.AddDimensionWithVehicleCapacity(didx, 0, [int(cap * 100)] * n_veh, True, "Capacity")
    params = pywrapcp.DefaultRoutingSearchParameters()
    params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    params.local_search_metaheuristic = routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    params.time_limit.FromSeconds(time_limit_s)
    solution = routing.SolveWithParameters(params)
    if solution is None:
        raise RuntimeError("solusi CVRP tidak ditemukan")
    routes = []
    for v in range(n_veh):
        idx = routing.Start(v); seq = []; load = 0.0; dist_m = 0
        while not routing.IsEnd(idx):
            node = manager.IndexToNode(idx)
            seq.append(node); load += float(nodes.loc[node, "waste_ton"])
            nxt = solution.Value(routing.NextVar(idx))
            dist_m += routing.GetArcCostForVehicle(idx, nxt, v)
            idx = nxt
        seq.append(0)
        if len(seq) > 2:
            routes.append({"truk": v + 1, "urutan": [nodes.loc[n, "name"] for n in seq],
                           "rute_idx": seq, "muatan_ton": round(load, 2),
                           "jarak_km": round(dist_m / 1000.0, 2)})
    return {"status": "OPTIMAL" if solution else "NO_SOLUTION", "routes": routes,
            "total_km": round(sum(r["jarak_km"] for r in routes), 2), "nodes": nodes}


if __name__ == "__main__":
    res = solve_cvrp()
    print("jarak total (km):", res["total_km"], "| jumlah rute:", len(res["routes"]))
    for r in res["routes"]:
        print(f"  Truk {r['truk']} ({r['muatan_ton']} ton, {r['jarak_km']} km): " + " -> ".join(r["urutan"]))
