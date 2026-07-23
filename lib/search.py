"""Stream graphs from nauty's geng and hunt for counterexamples.

Usage pattern:
    from lib.search import search_geng
    bad = search_geng(lambda G: alpha(G) >= something(G), n_range=range(4, 11),
                      geng_args=["-c"])  # -c = connected only
Returns list of (n, graph6, G) failing the predicate.
"""
import subprocess

import networkx as nx


def graphs_geng(nv, geng_args=("-c",), extra=()):  # yields nx.Graph
    cmd = ["geng", "-q", *geng_args, str(nv), *extra]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True, bufsize=1 << 20)
    try:
        for line in proc.stdout:
            yield nx.from_graph6_bytes(line.strip().encode())
    finally:
        proc.stdout.close()
        proc.wait()


def search_geng(predicate, n_range, geng_args=("-c",), max_hits=5, verbose=True,
                extra=()):
    """predicate(G) -> True means conjecture HOLDS; collect graphs where it fails."""
    hits = []
    for nv in n_range:
        count = 0
        for G in graphs_geng(nv, geng_args, extra):
            count += 1
            if not predicate(G):
                g6 = nx.to_graph6_bytes(G, header=False).decode().strip()
                hits.append((nv, g6, G))
                if verbose:
                    print(f"  COUNTEREXAMPLE n={nv}: {g6}")
                if len(hits) >= max_hits:
                    return hits
        if verbose:
            print(f"n={nv}: checked {count} graphs, {len(hits)} hits total")
    return hits
