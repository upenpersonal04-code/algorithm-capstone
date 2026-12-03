"""Run this file:  python main.py

Demo 1 - small hand-made dataset (evidence for Phases 2 and 3)
Demo 2 - increasing input sizes (shows how the algorithms scale)
"""
import time

from models import Parcel
from graph import build_graph, dijkstra, get_path
from sorting import sort_parcels
from knapsack import knapsack
from tsp import nearest_neighbor_route
from planner import plan_trip
from data_gen import random_graph, random_parcels


def small_demo():
    print("=" * 70)
    print("DEMO 1: small dataset (capacity 15 kg, depot = node 0)")
    print("=" * 70)
    parcels = [
        Parcel(1, 5, 60, 6, 3),  Parcel(2, 8, 80, 2, 1),
        Parcel(3, 4, 40, 6, 5),  Parcel(4, 6, 70, 12, 2),
        Parcel(5, 3, 30, 2, 4),  Parcel(6, 7, 50, 24, 6),
    ]
    edges = [(0, 1, 4), (0, 2, 6), (1, 2, 5), (1, 3, 10), (2, 4, 3),
             (3, 5, 4), (4, 5, 7), (4, 6, 9), (5, 6, 2), (0, 6, 20)]
    graph = build_graph(edges, 7)
    res = plan_trip(parcels, graph, 15)

    print("\nPhase 2 - Parcels sorted by deadline (then value):")
    print(f"{'ID':>3} {'Wt':>3} {'Value':>5} {'Deadline':>8} {'Dest':>4}")
    for p in res["sorted"]:
        print(f"{p.pid:>3} {p.weight:>3} {p.value:>5} {p.deadline:>8} {p.dest:>4}")

    print("\nPhase 2 - Knapsack DP table (rows = parcels considered, cols = weight 0..15):")
    print("      " + " ".join(f"{w:>3}" for w in range(16)))
    for i, row in enumerate(res["dp"]):
        label = "none" if i == 0 else f"P{res['sorted'][i - 1].pid}"
        print(f"{label:>5} " + " ".join(f"{v:>3}" for v in row))
    print("\nSelected parcels :", [p.pid for p in res["chosen"]])
    print("Total weight     :", sum(p.weight for p in res["chosen"]), "kg / 15 kg")
    print("Total value      :", res["value"])

    print("\nPhase 3 - Dijkstra shortest distances from depot (node 0):")
    dist, prev = dijkstra(graph, 0)
    for node in sorted(dist):
        print(f"  0 -> {node}: {dist[node]:>3} km   path {get_path(prev, 0, node)}")

    print("\nPhase 3 - Nearest-neighbour route:")
    print("  Stop order   :", res["order"])
    print("  Full path    :", res["path"])
    print("  Route length :", res["distance"], "km")


def scaling_test():
    print("\n" + "=" * 70)
    print("DEMO 2: performance as input size grows")
    print("=" * 70)
    print(f"{'Parcels':>8} {'Nodes':>6} {'Cap':>5} {'Sort(ms)':>9} "
          f"{'Knap(ms)':>9} {'Route(ms)':>10} {'Picked':>7} {'Value':>7} {'Km':>6}")
    for n in (10, 50, 100, 500, 1000):
        nodes = max(10, n // 2)
        cap = max(30, n // 2)
        graph = random_graph(nodes, nodes * 2, seed=n)
        parcels = random_parcels(n, nodes, seed=n)

        t = time.perf_counter()
        sp = sort_parcels(parcels)
        t_sort = (time.perf_counter() - t) * 1000

        t = time.perf_counter()
        val, chosen, _ = knapsack(sp, cap)
        t_knap = (time.perf_counter() - t) * 1000

        stops = sorted({p.dest for p in chosen})
        t = time.perf_counter()
        _, km, _ = nearest_neighbor_route(graph, 0, stops)
        t_route = (time.perf_counter() - t) * 1000

        print(f"{n:>8} {nodes:>6} {cap:>5} {t_sort:>9.2f} {t_knap:>9.2f} "
              f"{t_route:>10.2f} {len(chosen):>7} {val:>7} {km:>6}")
    print("\nObservation: sorting grows ~ n log n, knapsack ~ n x capacity,"
          "\nrouting with the number of stops (one Dijkstra per stop).")


if __name__ == "__main__":
    small_demo()
    scaling_test()
