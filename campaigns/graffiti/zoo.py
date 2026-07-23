"""Family zoo + random probe for the 17 open WoW conjectures.

Reports the minimum margin seen per conjecture and the graph achieving it.
Violations (margin < 0) are printed immediately.
"""
import sys, os, math, random, itertools
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import networkx as nx
import wow


def lollipop(a, p):
    return nx.lollipop_graph(a, p)


def dumbbell(a, p, c):
    G = nx.complete_graph(a)
    off = a
    prev = 0
    for i in range(p):
        G.add_edge(prev, off + i); prev = off + i
    base = a + p
    G.add_edges_from((base + u, base + v)
                     for u, v in nx.complete_graph(c).edges())
    G.add_edge(prev, base)
    return G


def kite(a, p):  # clique + pendant path (same as lollipop)
    return nx.lollipop_graph(a, p)


def broom(p, leaves):  # path with star at the end
    G = nx.path_graph(p)
    for i in range(leaves):
        G.add_edge(p - 1, p + i)
    return G


def complete_split(s, k):  # clique K_s joined to independent set of size k
    G = nx.complete_graph(s)
    for i in range(k):
        for j in range(s):
            G.add_edge(s + i, j)
    return G


def double_star(a, b):
    G = nx.Graph([("u", "v")])
    for i in range(a):
        G.add_edge("u", ("a", i))
    for i in range(b):
        G.add_edge("v", ("b", i))
    return nx.convert_node_labels_to_integers(G)


def crown(k):  # K_{k,k} minus perfect matching
    G = nx.complete_bipartite_graph(k, k)
    for i in range(k):
        G.remove_edge(i, k + i)
    return G


def cbip_plus_edge(a, b):
    G = nx.complete_bipartite_graph(a, b)
    if a >= 2:
        G.add_edge(0, 1)
    return G


def cbip_minus_edge(a, b):
    G = nx.complete_bipartite_graph(a, b)
    G.remove_edge(0, a)
    return G


def cbip_pendant(a, b):
    G = nx.complete_bipartite_graph(a, b)
    G.add_edge(0, a + b)
    return G


def star_plus_path(k, p):  # star K_{1,k} with a path of length p glued to center
    G = nx.star_graph(k)
    prev = 0
    for i in range(p):
        G.add_edge(prev, k + 1 + i); prev = k + 1 + i
    return G


def subdivided_star(k, t):  # star with each edge subdivided t times
    G = nx.Graph()
    for i in range(k):
        prev = "c"
        for j in range(t + 1):
            G.add_edge(prev, (i, j)); prev = (i, j)
    return nx.convert_node_labels_to_integers(G)


def families():
    fams = {}
    for a in range(3, 30, 2):
        for p in (1, 2, 3, 5, 10, 20, 40):
            fams[f"lollipop({a},{p})"] = lollipop(a, p)
    for a, p, c in itertools.product((3, 5, 7, 10, 15), (2, 5, 12, 25),
                                     (5, 10, 20)):
        fams[f"dumbbell({a},{p},{c})"] = dumbbell(a, p, c)
    for a in range(2, 16):
        for b in range(a, 17):
            fams[f"K{a},{b}"] = nx.complete_bipartite_graph(a, b)
            fams[f"K{a},{b}+e"] = cbip_plus_edge(a, b)
            fams[f"K{a},{b}-e"] = cbip_minus_edge(a, b)
            fams[f"K{a},{b}+pend"] = cbip_pendant(a, b)
    for k in range(3, 16):
        fams[f"crown{k}"] = crown(k)
        fams[f"CP{k}"] = nx.complete_multipartite_graph(*([2] * k))
        fams[f"K3x{k}"] = nx.complete_multipartite_graph(*([3] * k)) if k <= 8 else nx.complete_graph(2)
    for s, k in itertools.product(range(2, 12), (1, 2, 5, 10, 20, 40)):
        fams[f"split({s},{k})"] = complete_split(s, k)
    for a, b in itertools.product((1, 3, 8, 20, 40), repeat=2):
        fams[f"dstar({a},{b})"] = double_star(a, b)
    for k, p in itertools.product((3, 8, 20, 50), (2, 5, 15, 40)):
        fams[f"star+path({k},{p})"] = star_plus_path(k, p)
        fams[f"broom({p},{k})"] = broom(p, k)
    for k, t in itertools.product((3, 5, 10, 25), (1, 2, 4)):
        fams[f"subdivstar({k},{t})"] = subdivided_star(k, t)
    for nq in range(3, 8):
        fams[f"Q{nq}"] = nx.hypercube_graph(nq)
    for nn in (10, 20, 40, 80):
        fams[f"P{nn}"] = nx.path_graph(nn)
        fams[f"C{nn}"] = nx.cycle_graph(nn)
        fams[f"K{nn}"] = nx.complete_graph(nn)
        fams[f"wheel{nn}"] = nx.wheel_graph(nn)
        fams[f"star{nn}"] = nx.star_graph(nn)
    fams["petersen"] = nx.petersen_graph()
    fams["kneser(7,3)"] = nx.kneser_graph(7, 3)
    fams["kneser(9,3)"] = nx.kneser_graph(9, 3)
    fams["heawood"] = nx.heawood_graph()
    fams["mcgee"] = nx.LCF_graph(24, [12, 7, -7], 8)
    fams["pappus"] = nx.LCF_graph(18, [5, 7, -7, 7, -7, -5], 3)
    return fams


def random_graphs(rng, count=400):
    for _ in range(count):
        nv = rng.choice([12, 15, 20, 30, 50, 80, 120])
        p = rng.choice([1.5 / nv, 2.5 / nv, 4 / nv, 0.1, 0.3, 0.5, 0.8])
        G = nx.gnp_random_graph(nv, p, seed=rng.randint(0, 10**9))
        if G.number_of_nodes() and nx.is_connected(G) and G.number_of_edges():
            yield f"gnp({nv},{p:.3f})", G
        Gt = nx.random_labeled_tree(nv, seed=rng.randint(0, 10**9))
        yield f"tree({nv})", Gt
        try:
            Gr = nx.random_regular_graph(rng.choice([3, 4, 5]), nv if nv % 2 == 0 else nv + 1,
                                         seed=rng.randint(0, 10**9))
            if nx.is_connected(Gr):
                yield f"reg({nv})", Gr
        except Exception:
            pass


def main():
    best = {}   # conj -> (margin, name)
    rng = random.Random(12345)

    def consider(name, G):
        if G.number_of_nodes() < 2 or G.number_of_edges() == 0:
            return
        if not nx.is_connected(G):
            return
        res = wow.check_all(G)
        for k, v in res.items():
            if isinstance(v, str):
                print(f"ERROR {k} {name}: {v}", flush=True)
                continue
            if v < -1e-7:
                print(f"VIOLATION {k} margin={v:.6f} graph={name} n={G.number_of_nodes()}", flush=True)
            if k not in best or v < best[k][0]:
                best[k] = (v, name)

    for name, G in families().items():
        consider(name, nx.convert_node_labels_to_integers(G))
    print("--- families done ---", flush=True)
    for name, G in random_graphs(rng):
        consider(name, G)
    print("--- random done ---\n", flush=True)

    print("Minimum margins seen:")
    for k in sorted(best, key=lambda k: best[k][0]):
        v, name = best[k]
        print(f"  {k:6s} min_margin={v:12.6f}  at {name}")
    print("ZOO DONE", flush=True)


if __name__ == "__main__":
    main()
