"""Graph invariants for conjecture testing.

Exact (exponential-time but fine for n <= ~12) implementations of the
NP-hard invariants, plus polynomial ones via networkx/numpy.
All functions take a networkx.Graph.
"""
from functools import lru_cache
from itertools import combinations
import math

import networkx as nx
import numpy as np


# ---------- basic ----------

def n(G):
    return G.number_of_nodes()


def m(G):
    return G.number_of_edges()


def degrees(G):
    return sorted((d for _, d in G.degree()), reverse=True)


def min_degree(G):
    return min(d for _, d in G.degree())


def max_degree(G):
    return max(d for _, d in G.degree())


# ---------- independence / clique / domination ----------

def independence_number(G):
    """alpha(G): max independent set, via complement clique."""
    return clique_number(nx.complement(G))


def clique_number(G):
    return max(len(c) for c in nx.find_cliques(G)) if G.number_of_nodes() else 0


def domination_number(G):
    """gamma(G): minimum dominating set (exact, small n)."""
    nodes = list(G.nodes())
    nbr = {v: set(G[v]) | {v} for v in nodes}
    for k in range(1, len(nodes) + 1):
        for S in combinations(nodes, k):
            covered = set()
            for v in S:
                covered |= nbr[v]
            if len(covered) == len(nodes):
                return k
    return len(nodes)


def total_domination_number(G):
    """gamma_t(G): every vertex (incl. those in S) has a neighbor in S."""
    nodes = list(G.nodes())
    nbr = {v: set(G[v]) for v in nodes}
    for k in range(1, len(nodes) + 1):
        for S in combinations(nodes, k):
            covered = set()
            for v in S:
                covered |= nbr[v]
            if len(covered) == len(nodes):
                return k
    return math.inf


def independent_domination_number(G):
    """i(G): minimum maximal independent set."""
    nodes = list(G.nodes())
    best = len(nodes)
    nbr = {v: set(G[v]) | {v} for v in nodes}
    for k in range(1, len(nodes) + 1):
        if k >= best:
            break
        for S in combinations(nodes, k):
            Sset = set(S)
            if any(G.has_edge(u, v) for u, v in combinations(S, 2)):
                continue
            covered = set()
            for v in S:
                covered |= nbr[v]
            if len(covered) == len(nodes):
                return k
    return best


# ---------- matching ----------

def matching_number(G):
    return len(nx.max_weight_matching(G, maxcardinality=True))


# ---------- zero forcing ----------

def zero_forcing_number(G):
    """Z(G): minimum size zero forcing set (exact, small n)."""
    nodes = list(G.nodes())
    nv = len(nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    nbrs = [frozenset(idx[u] for u in G[v]) for v in nodes]
    full = (1 << nv) - 1

    def closes(S):
        colored = S
        changed = True
        while changed and colored != full:
            changed = False
            for i in range(nv):
                if colored >> i & 1:
                    unc = [j for j in nbrs[i] if not (colored >> j & 1)]
                    if len(unc) == 1:
                        colored |= 1 << unc[0]
                        changed = True
        return colored == full

    for k in range(1, nv + 1):
        for S in combinations(range(nv), k):
            b = 0
            for i in S:
                b |= 1 << i
            if closes(b):
                return k
    return nv


# ---------- coloring ----------

def chromatic_number(G):
    """chi(G) exact via branch and bound on small graphs."""
    if G.number_of_nodes() == 0:
        return 0
    lo = clique_number(G)
    hi = max_degree(G) + 1
    for k in range(lo, hi + 1):
        if _colorable(G, k):
            return k
    return hi


def _colorable(G, k):
    nodes = sorted(G.nodes(), key=lambda v: -G.degree(v))
    color = {}

    def bt(i):
        if i == len(nodes):
            return True
        v = nodes[i]
        used = {color[u] for u in G[v] if u in color}
        for c in range(k):
            if c not in used:
                color[v] = c
                if bt(i + 1):
                    return True
                del color[v]
            if c not in used and c == max(color.values(), default=-1) + 0:
                pass
        return False

    return bt(0)


# ---------- distance ----------

def distance_matrix(G):
    nodes = sorted(G.nodes())
    sp = dict(nx.all_pairs_shortest_path_length(G))
    return np.array([[sp[u][v] for v in nodes] for u in nodes], dtype=float)


def diameter(G):
    return nx.diameter(G)


def radius(G):
    return nx.radius(G)


def wiener_index(G):
    return int(distance_matrix(G).sum() / 2)


def average_distance(G):
    nn = G.number_of_nodes()
    return distance_matrix(G).sum() / (nn * (nn - 1))


def eccentricities(G):
    return sorted(nx.eccentricity(G).values())


# ---------- spectra ----------

def adjacency_eigenvalues(G):
    A = nx.to_numpy_array(G, nodelist=sorted(G.nodes()))
    return np.sort(np.linalg.eigvalsh(A))


def distance_eigenvalues(G):
    return np.sort(np.linalg.eigvalsh(distance_matrix(G)))


def laplacian_eigenvalues(G):
    L = nx.laplacian_matrix(G, nodelist=sorted(G.nodes())).toarray().astype(float)
    return np.sort(np.linalg.eigvalsh(L))


def positive_eigenvalues(G, tol=1e-9):
    return int((adjacency_eigenvalues(G) > tol).sum())


def negative_eigenvalues(G, tol=1e-9):
    return int((adjacency_eigenvalues(G) < -tol).sum())


def spectral_radius(G):
    return float(adjacency_eigenvalues(G)[-1])


def rank(G, tol=1e-9):
    ev = adjacency_eigenvalues(G)
    return int((np.abs(ev) > tol).sum())


# ---------- degree-sequence derived ----------

def residue(G):
    """Havel-Hakimi residue: number of zeros remaining."""
    seq = degrees(G)
    while seq and seq[0] > 0:
        d = seq[0]
        seq = seq[1:]
        for i in range(d):
            seq[i] -= 1
        seq.sort(reverse=True)
        if seq and seq[-1] < 0:
            raise ValueError("not graphical")
    return len(seq)


def annihilation_number(G):
    """a(G): max k s.t. sum of k smallest degrees <= m."""
    seq = sorted(d for _, d in G.degree())
    mm = G.number_of_edges()
    s, k = 0, 0
    for d in seq:
        if s + d <= mm:
            s += d
            k += 1
        else:
            break
    return k


def randic_index(G):
    return sum(1.0 / math.sqrt(G.degree(u) * G.degree(v)) for u, v in G.edges())


def average_degree(G):
    return 2 * G.number_of_edges() / G.number_of_nodes()


# ---------- misc named invariants ----------

def girth(G):
    try:
        return nx.girth(G)
    except Exception:
        cycles = nx.cycle_basis(G)
        return min((len(c) for c in cycles), default=math.inf)


def vertex_connectivity(G):
    return nx.node_connectivity(G)


def edge_connectivity(G):
    return nx.edge_connectivity(G)


def is_claw_free(G):
    for v in G:
        nb = list(G[v])
        if len(nb) < 3:
            continue
        for trio in combinations(nb, 3):
            if not any(G.has_edge(a, b) for a, b in combinations(trio, 2)):
                return False
    return True


def is_triangle_free(G):
    return sum(nx.triangles(G).values()) == 0
