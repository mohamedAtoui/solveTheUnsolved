"""Written-on-the-Wall (Graffiti) invariants and open-conjecture margins.

Conventions (per WoW July 2004 + Brewster-Dinneen-Faber 1995 glossary):
- eigenvalues: adjacency matrix unless stated
- E(v) = # vertices at EVEN distance from v, INCLUDING v itself (distance 0)
  D(v) = # vertices at ODD distance from v
- gravity matrix: M[u,v] = deg(u)*deg(v) / ((n-1)*dist(u,v)), 0 on diagonal
- mean/deviation/variance of a matrix = over entries ABOVE the diagonal
- average distance = mean of pairwise distances (above diagonal)
- temperature t(v) = d(v)/(n-d(v))
- dual degree dd(v) = mean degree of neighbors of v
- derivative of a vector: sort ascending, consecutive differences
- length of a vector = Euclidean norm

Each conjecture function returns MARGIN = RHS - LHS of "LHS <= RHS".
Margin < 0  =>  counterexample candidate (re-verify at high precision).
"""
import math
import networkx as nx
import numpy as np

TOL = 1e-8


# ---------- invariant machinery ----------

def spectrum_adj(A):
    return np.linalg.eigvalsh(A)


def basics(G):
    """Compute everything once. Returns dict."""
    nodes = sorted(G.nodes())
    nv = len(nodes)
    A = nx.to_numpy_array(G, nodelist=nodes)
    deg = A.sum(axis=1)
    sp = dict(nx.all_pairs_shortest_path_length(G))
    Dist = np.array([[sp[u][v] for v in nodes] for u in nodes], dtype=float)
    ev = np.linalg.eigvalsh(A)
    L = np.diag(deg) - A
    evL = np.linalg.eigvalsh(L)
    iu = np.triu_indices(nv, k=1)
    # E/D vectors (E includes self: distance 0 is even)
    Evec = (Dist % 2 == 0).sum(axis=1)          # includes self
    Dvec = (Dist % 2 == 1).sum(axis=1)
    # gravity
    with np.errstate(divide="ignore"):
        invd = np.where(Dist > 0, 1.0 / np.where(Dist > 0, Dist, 1), 0.0)
    Grav = np.outer(deg, deg) * invd / (nv - 1)
    np.fill_diagonal(Grav, 0.0)
    return dict(G=G, n=nv, m=G.number_of_edges(), A=A, deg=deg, Dist=Dist,
                ev=ev, evL=evL, iu=iu, Evec=Evec, Dvec=Dvec, Grav=Grav)


def randic(b):
    G, deg = b["G"], b["deg"]
    idx = {v: i for i, v in enumerate(sorted(G.nodes()))}
    return sum(1.0 / math.sqrt(deg[idx[u]] * deg[idx[v]]) for u, v in G.edges())


def min_gap(vals):
    s = np.sort(vals)
    d = np.diff(s)
    return d.min() if len(d) else math.inf


def mean_upper(M, iu):
    return M[iu].mean()


def dual_degrees(b):
    A, deg = b["A"], b["deg"]
    return (A @ deg) / deg  # requires min degree >= 1


def eig_dist(b):
    return np.linalg.eigvalsh(b["Dist"])


def pos(vals):
    return vals[vals > TOL]


def neg(vals):
    return vals[vals < -TOL]


def nonpos(vals):
    return vals[vals <= TOL]


# ---------- class predicates ----------

def class_sumD_le_sumE(b):
    return b["Dvec"].sum() <= b["Evec"].sum()


def class_girth5(b):
    G = b["G"]
    if b["m"] < 3:
        return True
    g = nx.girth(G)
    return g >= 5


def class_trianglefree(b):
    return np.trace(np.linalg.matrix_power(b["A"], 3)) < 0.5


# ---------- conjectures: return margin (>=0 means holds) ----------

def c20(b):   # n+ <= sum of positive eigenvalues
    p = pos(b["ev"])
    return p.sum() - len(p)


def c21(b):   # n- <= sum of positive eigenvalues
    return pos(b["ev"]).sum() - len(neg(b["ev"]))


def c129(b):  # std of Laplacian spectrum <= Randic
    return randic(b) - b["evL"].std()


def c143(b):  # variance of positive adjacency eigenvalues <= m / avg distance
    avg_d = mean_upper(b["Dist"], b["iu"])
    p = pos(b["ev"])
    return b["m"] / avg_d - p.var()


def c195(b):  # [sumD<=sumE, connected] lambda_max <= max E
    return b["Evec"].max() - b["ev"][-1]


def c198(b):  # [sumD<=sumE] min gap of adjacency spectrum <= n / mean gravity
    mg = mean_upper(b["Grav"], b["iu"])
    return b["n"] / mg - min_gap(b["ev"])


def c219(b):  # [triangle-free] lambda_2(Gravity) <= # nonedges
    evG = np.linalg.eigvalsh(b["Grav"])
    nonedges = b["n"] * (b["n"] - 1) // 2 - b["m"]
    return nonedges - evG[-2]


def c252(b):  # min gap Laplacian <= sum 1/dualdegree
    return (1.0 / dual_degrees(b)).sum() - min_gap(b["evL"])


def c254(b):  # min gap Laplacian <= sum 1/D(v)
    if (b["Dvec"] == 0).any():
        return math.inf
    return (1.0 / b["Dvec"]).sum() - min_gap(b["evL"])


def c262(b):  # -lambda_min <= max E
    return b["Evec"].max() + b["ev"][0]


def c284(b):  # [girth>=5] min dual degree <= -lambda_min(Dist)
    return -eig_dist(b)[0] - dual_degrees(b).min()


def c290(b):  # [girth>=5] -2nd smallest adjacency eigenvalue <= m/mean gravity
    mg = mean_upper(b["Grav"], b["iu"])
    return b["m"] / mg + b["ev"][1]


def c292(b):  # [girth>=5] min positive adjacency eigenvalue <= n/mean gravity
    p = pos(b["ev"])
    if len(p) == 0:
        return math.inf
    mg = mean_upper(b["Grav"], b["iu"])
    return b["n"] / mg - p.min()


def c295(b):  # [girth>=5] n+(Dist) <= n/mean gravity
    mg = mean_upper(b["Grav"], b["iu"])
    return b["n"] / mg - len(pos(eig_dist(b)))


def c322(b):  # [triangle-free] sum 1/E(v) <= spread of distance spectrum
    ed = eig_dist(b)
    return (ed[-1] - ed[0]) - (1.0 / b["Evec"]).sum()


def c698(b):  # length of negative adjacency eigenvalues <= Randic
    return randic(b) - math.sqrt((neg(b["ev"]) ** 2).sum())


def c712(b):  # min temperature <= # nonpositive adjacency eigenvalues
    t = b["deg"] / (b["n"] - b["deg"])
    return len(nonpos(b["ev"])) - t.min()


def c714(b):  # -mean of nonpositive eigenvalues <= sum 1/temperature
    npos = nonpos(b["ev"])
    if len(npos) == 0:
        return math.inf
    t_inv = (b["n"] - b["deg"]) / b["deg"]
    return t_inv.sum() + npos.mean()


CONJECTURES = {
    "c20": (c20, None), "c21": (c21, None), "c129": (c129, None),
    "c143": (c143, None),
    "c195": (c195, class_sumD_le_sumE), "c198": (c198, class_sumD_le_sumE),
    "c219": (c219, class_trianglefree),
    "c252": (c252, None), "c254": (c254, None), "c262": (c262, None),
    "c284": (c284, class_girth5), "c290": (c290, class_girth5),
    "c292": (c292, class_girth5), "c295": (c295, class_girth5),
    "c322": (c322, class_trianglefree),
    "c698": (c698, None), "c712": (c712, None), "c714": (c714, None),
}


def check_all(G, only=None):
    """Return {name: margin} for all applicable conjectures; violations negative."""
    b = basics(G)
    out = {}
    for name, (fn, cls) in CONJECTURES.items():
        if only and name not in only:
            continue
        if cls is not None and not cls(b):
            continue
        try:
            out[name] = fn(b)
        except Exception as e:
            out[name] = f"ERR:{e}"
    return out
