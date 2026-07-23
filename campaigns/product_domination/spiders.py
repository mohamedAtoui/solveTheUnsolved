"""Targeted spider-pair sweep for gamma_t(G box H) >= gamma(G x H).

Tight pairs at small n are paths x spiders; push the same families larger.
Spiders = one center with legs of lengths l1..lk (paths are 2-leg spiders).
"""
import sys, os, time
from itertools import combinations_with_replacement
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import networkx as nx
from sweep import gamma_ilp, gamma_t_ilp, greedy_dom_ub


def spider(legs):
    G = nx.Graph()
    G.add_node("c")
    for i, L in enumerate(legs):
        prev = "c"
        for j in range(L):
            G.add_edge(prev, (i, j)); prev = (i, j)
    return nx.convert_node_labels_to_integers(G)


def all_spiders(nmin, nmax, maxleg=4):
    out = []
    for k in range(2, 7):
        for legs in combinations_with_replacement(range(1, maxleg + 1), k):
            n = 1 + sum(legs)
            if nmin <= n <= nmax:
                out.append((legs, spider(legs)))
    return out


def main():
    sps = all_spiders(5, 13)
    print(f"{len(sps)} spiders", flush=True)
    t0 = time.time()
    tight = []
    for i, (la, G) in enumerate(sps):
        for lb, H in sps[i:]:
            na, nb = G.number_of_nodes(), H.number_of_nodes()
            if na * nb > 150:
                continue
            box = nx.cartesian_product(G, H)
            tens = nx.tensor_product(G, H)
            gt = gamma_t_ilp(box)
            if greedy_dom_ub(tens) <= gt:
                continue
            g = gamma_ilp(tens)
            if gt - g < 0:
                print(f"VIOLATION {la} x {lb}: gt_box={gt} g_tens={g}", flush=True)
            if gt - g < 1:
                tight.append((gt - g, la, lb, gt, g))
        print(f"[{time.time()-t0:6.0f}s] {i+1}/{len(sps)}", flush=True)
    tight.sort()
    print("\nmargin-0 pairs:")
    for margin, la, lb, gt, g in tight[:40]:
        print(f"  {la} x {lb}: gt_box={gt} g_tens={g}")
    print("SPIDERS DONE", flush=True)


if __name__ == "__main__":
    main()
