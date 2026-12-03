"""Phase 3a - Customer graph (adjacency list) and Dijkstra's algorithm."""
import heapq

INF = float("inf")


def build_graph(edges, n_nodes):
    """Undirected weighted graph: {node: [(neighbour, distance_km), ...]}."""
    g = {i: [] for i in range(n_nodes)}
    for u, v, d in edges:
        g[u].append((v, d))
        g[v].append((u, d))
    return g


def dijkstra(graph, source):
    """Shortest distance from source to every node, plus predecessor map.
    Time O((V + E) log V) with a binary heap."""
    dist = {node: INF for node in graph}
    prev = {node: None for node in graph}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                      # outdated heap entry
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def get_path(prev, source, target):
    """Rebuild the node path source -> target from the predecessor map."""
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path if path and path[0] == source else []
