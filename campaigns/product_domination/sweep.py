"""TxGraffiti Conjecture 3 (arXiv 2409.19379):
    For connected G, H with n(G), n(H) >= 2:  gamma_t(G box H) >= gamma(G x H)

Sweep all pairs of small connected graphs, compute both sides exactly via ILP,
log violations.
"""
import sys, itertools, time
sys.path.insert(0, sys.path[0] + "/../..")

import networkx as nx
import pulp

from lib.search import graphs_geng


def gamma_ilp(G):
    """Exact domination number via ILP (CBC)."""
    prob = pulp.LpProblem("dom", pulp.LpMinimize)
    x = {v: pulp.LpVariable(f"x{i}", cat="Binary") for i, v in enumerate(G.nodes())}
    prob += pulp.lpSum(x.values())
    for v in G.nodes():
        prob += x[v] + pulp.lpSum(x[u] for u in G[v]) >= 1
    prob.solve(pulp.PULP_CBC_CMD(msg=0))
    assert pulp.LpStatus[prob.status] == "Optimal"
    return int(round(pulp.value(prob.objective)))


def gamma_t_ilp(G):
    """Exact total domination number via ILP. Requires no isolated vertices."""
    prob = pulp.LpProblem("tdom", pulp.LpMinimize)
    x = {v: pulp.LpVariable(f"x{i}", cat="Binary") for i, v in enumerate(G.nodes())}
    prob += pulp.lpSum(x.values())
    for v in G.nodes():
        prob += pulp.lpSum(x[u] for u in G[v]) >= 1  # open neighborhood
    prob.solve(pulp.PULP_CBC_CMD(msg=0))
    assert pulp.LpStatus[prob.status] == "Optimal"
    return int(round(pulp.value(prob.objective)))


def greedy_dom_ub(G):
    """Fast greedy upper bound on gamma(G)."""
    undominated = set(G.nodes())
    S = 0
    closed = {v: set(G[v]) | {v} for v in G.nodes()}
    while undominated:
        v = max(G.nodes(), key=lambda u: len(closed[u] & undominated))
        undominated -= closed[v]
        S += 1
    return S


def check_pair(G, H):
    box = nx.cartesian_product(G, H)
    tens = nx.tensor_product(G, H)
    gt_box = gamma_t_ilp(box)
    # quick accept: greedy UB on gamma(tensor) already <= gt_box?
    if greedy_dom_ub(tens) <= gt_box:
        return gt_box, None, True
    g_tens = gamma_ilp(tens)
    return gt_box, g_tens, g_tens <= gt_box


def main(max_n=6):
    pools = {k: [nx.convert_node_labels_to_integers(G) for G in graphs_geng(k)]
             for k in range(2, max_n + 1)}
    for k, p in pools.items():
        print(f"n={k}: {len(p)} connected graphs", flush=True)

    pairs = []
    for a in range(2, max_n + 1):
        for b in range(a, max_n + 1):
            pairs.append((a, b))
    pairs.sort(key=lambda ab: ab[0] * ab[1])

    t0 = time.time()
    total = 0
    for a, b in pairs:
        cnt = 0
        for i, G in enumerate(pools[a]):
            Hs = pools[b] if a != b else pools[b][i:]
            for H in Hs:
                cnt += 1
                total += 1
                gt, g, ok = check_pair(G, H)
                if not ok:
                    g6G = nx.to_graph6_bytes(G, header=False).decode().strip()
                    g6H = nx.to_graph6_bytes(H, header=False).decode().strip()
                    print(f"VIOLATION: G={g6G} (n={a}) H={g6H} (n={b}) "
                          f"gamma_t(box)={gt} gamma(tensor)={g}", flush=True)
        print(f"[{time.time()-t0:7.1f}s] ({a},{b}): {cnt} pairs done, "
              f"{total} total", flush=True)
    print("SWEEP COMPLETE", flush=True)


if __name__ == "__main__":
    main(max_n=int(sys.argv[1]) if len(sys.argv) > 1 else 6)
