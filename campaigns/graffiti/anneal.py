"""Simulated annealing to minimize a WoW conjecture margin over graphs.

Moves: single edge toggle (keeping graph connected, plus class constraint).
Restarts from random seeds and from near-equality structured seeds.

Usage: anneal.py <conjecture> <n> [iters] [restarts]
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import networkx as nx
import wow

TRIANGLE_FREE = {"c219", "c322"}
GIRTH5 = {"c284", "c290", "c292", "c295"}
SUMDE = {"c195", "c198"}


def class_ok(name, G):
    b = None
    if name in TRIANGLE_FREE or name in GIRTH5:
        A = nx.to_numpy_array(G)
        import numpy as np
        if np.trace(np.linalg.matrix_power(A, 3)) > 0.5:
            return False
        if name in GIRTH5:
            g = nx.girth(G)
            if g < 5:
                return False
    if name in SUMDE:
        b = wow.basics(G)
        if not wow.class_sumD_le_sumE(b):
            return False
    return True


def margin(name, G):
    fn, _ = wow.CONJECTURES[name]
    return fn(wow.basics(G))


def random_seed_graph(name, n, rng):
    while True:
        if name in GIRTH5:
            # random subgraph of a random regular-ish sparse graph, keep girth>=5
            G = nx.gnp_random_graph(n, 2.2 / n, seed=rng.randint(0, 10**9))
        elif name in TRIANGLE_FREE:
            G = nx.bipartite.random_graph(n // 2, n - n // 2, 0.35,
                                          seed=rng.randint(0, 10**9))
            G = nx.convert_node_labels_to_integers(G)
        else:
            G = nx.gnp_random_graph(n, rng.choice([0.15, 0.3, 0.5, 0.7]),
                                    seed=rng.randint(0, 10**9))
        if G.number_of_nodes() != n or G.number_of_edges() == 0:
            continue
        if not nx.is_connected(G):
            continue
        if name in GIRTH5 and (G.number_of_edges() >= 3):
            try:
                if nx.girth(G) < 5:
                    continue
            except Exception:
                pass
        if class_ok(name, G):
            return G


def anneal(name, n, iters, rng, G0=None, T0=1.0, Tend=0.005):
    G = G0.copy() if G0 is not None else random_seed_graph(name, n, rng)
    cur = margin(name, G)
    best, bestG = cur, G.copy()
    nodes = list(G.nodes())
    for it in range(iters):
        T = T0 * (Tend / T0) ** (it / iters)
        u, v = rng.sample(nodes, 2)
        if G.has_edge(u, v):
            G.remove_edge(u, v)
            if not nx.is_connected(G):
                G.add_edge(u, v)
                continue
        else:
            G.add_edge(u, v)
        if not class_ok(name, G):
            # revert
            if G.has_edge(u, v):
                G.remove_edge(u, v)
            else:
                G.add_edge(u, v)
            continue
        new = margin(name, G)
        if new <= cur or rng.random() < math.exp(-(new - cur) / max(T, 1e-9)):
            cur = new
            if new < best:
                best, bestG = new, G.copy()
                if best < -1e-7:
                    return best, bestG
        else:
            if G.has_edge(u, v):
                G.remove_edge(u, v)
            else:
                G.add_edge(u, v)
    return best, bestG


def main():
    name = sys.argv[1]
    n = int(sys.argv[2])
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
    restarts = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    rng = random.Random(hash((name, n)) & 0xFFFFFFFF)

    overall = math.inf
    for r in range(restarts):
        best, bestG = anneal(name, n, iters, rng)
        g6 = nx.to_graph6_bytes(bestG, header=False).decode().strip()
        tag = "  *** VIOLATION ***" if best < -1e-7 else ""
        print(f"{name} n={n} restart={r}: best margin {best:.6f}  g6={g6}{tag}",
              flush=True)
        overall = min(overall, best)
        if best < -1e-7:
            break
    print(f"{name} n={n} OVERALL {overall:.6f}", flush=True)


if __name__ == "__main__":
    main()
