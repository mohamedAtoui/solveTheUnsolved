"""Tree-pair sweep for gamma_t(G box H) >= gamma(G x H), factors 7..9 vertices.

Bipartite factors disconnect the tensor product -> gamma inflates; most
promising refutation zone. Also logs tightest margins.
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import networkx as nx
from sweep import gamma_ilp, gamma_t_ilp, greedy_dom_ub
from lib.search import graphs_geng


def trees(nv):
    # geng with n-1 edges and connected = trees
    return list(graphs_geng(nv, geng_args=("-c",), extra=(f"{nv-1}:{nv-1}",)))


def main():
    pools = {k: trees(k) for k in range(4, 10)}
    for k, p in pools.items():
        print(f"trees n={k}: {len(p)}", flush=True)
    allt = [(k, i, T) for k, ts in pools.items() for i, T in enumerate(ts)]
    t0 = time.time()
    tight = []
    done = 0
    for ai in range(len(allt)):
        ka, ia, G = allt[ai]
        for bi in range(ai, len(allt)):
            kb, ib, H = allt[bi]
            if ka * kb > 81:
                continue
            box = nx.cartesian_product(G, H)
            tens = nx.tensor_product(G, H)
            gt = gamma_t_ilp(box)
            if greedy_dom_ub(tens) <= gt:
                continue
            g = gamma_ilp(tens)
            margin = gt - g
            if margin < 2:
                g6G = nx.to_graph6_bytes(G, header=False).decode().strip()
                g6H = nx.to_graph6_bytes(H, header=False).decode().strip()
                tight.append((margin, g6G, g6H, gt, g))
                if margin < 0:
                    print(f"VIOLATION G={g6G} H={g6H} gt_box={gt} g_tens={g}",
                          flush=True)
            done += 1
        print(f"[{time.time()-t0:7.0f}s] outer {ai+1}/{len(allt)} "
              f"(n={ka}) done={done}", flush=True)
    tight.sort()
    print("\ntightest:")
    for margin, g6G, g6H, gt, g in tight[:30]:
        print(f"  margin={margin} G={g6G} H={g6H} gt_box={gt} g_tens={g}")
    print("TREES DONE", flush=True)


if __name__ == "__main__":
    main()
