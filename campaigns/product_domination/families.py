"""Structured-family probe for gamma_t(G box H) >= gamma(G x H).

Degenerate/extremal families where product domination behaves oddly:
paths, cycles, stars, double stars, complete, complete bipartite,
complete split, spiders, subdivided stars, corona-type graphs.
"""
import sys, itertools
sys.path.insert(0, sys.path[0] + "/../..")

import networkx as nx
from sweep import gamma_ilp, gamma_t_ilp, greedy_dom_ub


def spider(legs, leglen):
    G = nx.Graph()
    G.add_node("c")
    for i in range(legs):
        prev = "c"
        for j in range(leglen):
            v = (i, j)
            G.add_edge(prev, v)
            prev = v
    return nx.convert_node_labels_to_integers(G)


def double_star(a, b):
    G = nx.Graph()
    G.add_edge("u", "v")
    for i in range(a):
        G.add_edge("u", ("a", i))
    for i in range(b):
        G.add_edge("v", ("b", i))
    return nx.convert_node_labels_to_integers(G)


def corona_k1(G):
    """G with a pendant vertex attached to every vertex."""
    H = G.copy()
    for v in list(G.nodes()):
        H.add_edge(v, ("p", v))
    return nx.convert_node_labels_to_integers(H)


def families():
    fams = {}
    for k in range(2, 12):
        fams[f"P{k}"] = nx.path_graph(k)
        fams[f"K{k}"] = nx.complete_graph(k)
        if k >= 3:
            fams[f"C{k}"] = nx.cycle_graph(k)
            fams[f"star{k}"] = nx.star_graph(k)   # K_{1,k}
    for a, b in [(2, 2), (2, 3), (3, 3), (2, 5), (4, 4), (3, 5)]:
        fams[f"K{a},{b}"] = nx.complete_bipartite_graph(a, b)
        fams[f"dstar{a},{b}"] = double_star(a, b)
    for legs, ln in [(3, 2), (4, 2), (5, 2), (3, 3), (4, 3)]:
        fams[f"spider{legs}x{ln}"] = spider(legs, ln)
    fams["coronaC4"] = corona_k1(nx.cycle_graph(4))
    fams["coronaC5"] = corona_k1(nx.cycle_graph(5))
    fams["coronaK4"] = corona_k1(nx.complete_graph(4))
    fams["coronaP4"] = corona_k1(nx.path_graph(4))
    fams["petersen"] = nx.petersen_graph()
    fams["hypercube3"] = nx.hypercube_graph(3)
    return {k: nx.convert_node_labels_to_integers(v) for k, v in fams.items()}


def main(max_product=200):
    fams = families()
    names = sorted(fams)
    results = []
    for na, nb in itertools.combinations_with_replacement(names, 2):
        G, H = fams[na], fams[nb]
        if G.number_of_nodes() * H.number_of_nodes() > max_product:
            continue
        box = nx.cartesian_product(G, H)
        tens = nx.tensor_product(G, H)
        gt = gamma_t_ilp(box)
        if greedy_dom_ub(tens) <= gt:
            continue
        g = gamma_ilp(tens)
        margin = gt - g
        results.append((margin, na, nb, gt, g))
        if margin < 0:
            print(f"VIOLATION: {na} x {nb}: gamma_t(box)={gt} gamma(tensor)={g}",
                  flush=True)
    results.sort()
    print("\nTightest margins (gamma_t(box) - gamma(tensor)):")
    for margin, na, nb, gt, g in results[:25]:
        print(f"  {na:12s} {nb:12s} gt_box={gt:3d} g_tens={g:3d} margin={margin}")
    print("FAMILY PROBE COMPLETE", flush=True)


if __name__ == "__main__":
    main()
