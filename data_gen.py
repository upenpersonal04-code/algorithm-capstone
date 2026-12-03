"""Random test-data generators (seeded, so results are repeatable)."""
import random
from models import Parcel
from graph import build_graph


def random_graph(n_nodes, extra_edges, seed):
    rnd = random.Random(seed)
    # a ring guarantees the graph is connected
    edges = [(i, (i + 1) % n_nodes, rnd.randint(2, 20)) for i in range(n_nodes)]
    for _ in range(extra_edges):
        u, v = rnd.sample(range(n_nodes), 2)
        edges.append((u, v, rnd.randint(2, 20)))
    return build_graph(edges, n_nodes)


def random_parcels(n, n_nodes, seed):
    rnd = random.Random(seed)
    return [Parcel(i + 1, rnd.randint(1, 15), rnd.randint(10, 100),
                   rnd.randint(1, 48), rnd.randint(1, n_nodes - 1))
            for i in range(n)]
