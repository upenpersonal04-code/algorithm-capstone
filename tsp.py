"""Phase 3b - Nearest-neighbour TSP approximation for the delivery route."""
from graph import dijkstra, get_path


def nearest_neighbor_route(graph, depot, stops):
    """
    Start at the depot, repeatedly drive to the closest unvisited stop
    (distances from Dijkstra), then return to the depot.
    Returns (stop_order, total_distance, full_node_path).
    """
    needed = set(stops) | {depot}
    sp = {s: dijkstra(graph, s) for s in needed}     # one Dijkstra per stop

    order, total, current = [depot], 0, depot
    full_path = [depot]
    remaining = set(stops)

    while remaining:
        nxt = min(remaining, key=lambda s: sp[current][0][s])
        total += sp[current][0][nxt]
        full_path += get_path(sp[current][1], current, nxt)[1:]
        order.append(nxt)
        remaining.remove(nxt)
        current = nxt

    total += sp[current][0][depot]                   # return to depot
    full_path += get_path(sp[current][1], current, depot)[1:]
    order.append(depot)
    return order, total, full_path
