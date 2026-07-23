import sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import networkx as nx
import wow
from lib.search import graphs_geng

for nv in range(4, 10):
    cnt = 0
    for G in graphs_geng(nv):
        cnt += 1
        res = wow.check_all(G)
        for k, v in res.items():
            if isinstance(v, float) and v < -1e-7:
                g6 = nx.to_graph6_bytes(G, header=False).decode().strip()
                print(f"VIOLATION {k} n={nv} margin={v} g6={g6}", flush=True)
            elif isinstance(v, str):
                g6 = nx.to_graph6_bytes(G, header=False).decode().strip()
                print(f"ERROR {k} n={nv} {v} g6={g6}", flush=True)
    print(f"n={nv}: {cnt} graphs checked", flush=True)
print("EXHAUSTIVE DONE", flush=True)
