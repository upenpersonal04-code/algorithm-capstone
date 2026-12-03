"""Ties all phases together: sort -> knapsack -> Dijkstra -> nearest-neighbour."""
from sorting import sort_parcels
from knapsack import knapsack
from tsp import nearest_neighbor_route


def plan_trip(parcels, graph, capacity, depot=0):
    sorted_parcels = sort_parcels(parcels)
    best_value, chosen, dp = knapsack(sorted_parcels, capacity)
    stops = sorted({p.dest for p in chosen if p.dest != depot})
    order, dist, path = nearest_neighbor_route(graph, depot, stops)
    return {
        "sorted": sorted_parcels, "chosen": chosen, "value": best_value,
        "dp": dp, "order": order, "distance": dist, "path": path,
    }
