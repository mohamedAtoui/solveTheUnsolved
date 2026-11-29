"""Numerical regression of the #698/#714 proof chains on NetworkX's graph atlas.

This is a newly committed reconstruction, not recovery of the old session script.
Eigensolvers use floating point; a passing run is not an exact proof certificate.
"""
from fractions import Fraction
import argparse
import json
from pathlib import Path

import networkx as nx
import numpy as np

from lib.invariants import adjacency_eigenvalues, randic_index


def check_graph(graph, tolerance=1e-7):
    n, m = len(graph), graph.number_of_edges()
    if n < 2 or not nx.is_connected(graph):
        raise ValueError("requires a connected simple graph with at least two vertices")
    degrees = [d for _, d in graph.degree()]
    delta, maximum = min(degrees), max(degrees)
    eigenvalues = adjacency_eigenvalues(graph)
    largest, least = float(eigenvalues[-1]), float(eigenvalues[0])
    negative = eigenvalues[eigenvalues < -1e-8]
    nonpositive = eigenvalues[eigenvalues <= 1e-8]
    lhs = float(-nonpositive.sum() / len(nonpositive))
    rhs_exact = sum((Fraction(n - d, d) for d in degrees), Fraction())
    rhs = float(rhs_exact)
    s = 2 * m
    # Conditions are exact integer/rational arithmetic, not eigensolver output.
    regimes = {
        "regular": delta == maximum,
        "half_density": s * (2 * n * n - 2 * n + 1) <= n**4,
        "max_degree": maximum**2 <= n * (n - maximum)
                      or maximum * (2 * n - delta) <= n * n,
    }
    chain = [
        lhs <= -least + tolerance,
        -least <= largest + tolerance,
        largest <= maximum + tolerance,
        -least <= n - delta + tolerance,
        largest + tolerance >= Fraction(2 * m, n),
        rhs + tolerance >= Fraction(n * (n - maximum), maximum),
        rhs + tolerance >= Fraction(n * n - s, maximum),
        least**2 <= s - largest**2 + tolerance,
        float(np.square(negative).sum()) <= m * m / largest**2 + tolerance,
        m / largest <= randic_index(graph) + tolerance,
    ]
    if not all(chain):
        raise AssertionError("proof-chain numerical check failed")
    if any(regimes.values()) and lhs > rhs + tolerance:
        raise AssertionError("#714 regime conclusion failed numerically")
    margin698 = randic_index(graph) - float(np.sqrt(np.square(negative).sum()))
    if margin698 < -tolerance:
        raise AssertionError("#698 numerical conclusion failed")
    return {"margin_698": margin698, "margin_714": rhs - lhs, "regimes": regimes}


def run(max_n=7):
    if not 2 <= max_n <= 7:
        raise ValueError("the built-in atlas covers at most seven vertices")
    counts = {"regular": 0, "half_density": 0, "max_degree": 0}
    checked, minimum698, minimum714 = 0, float("inf"), float("inf")
    for graph in nx.graph_atlas_g():
        if not 2 <= len(graph) <= max_n or not nx.is_connected(graph):
            continue
        result = check_graph(graph)
        checked += 1
        minimum698 = min(minimum698, result["margin_698"])
        minimum714 = min(minimum714, result["margin_714"])
        for name, applies in result["regimes"].items():
            counts[name] += int(applies)
    return {"method": "floating-point spectral regression; not an exact proof",
            "source": "networkx.graph_atlas_g", "max_vertices": max_n,
            "graphs_checked": checked, "absolute_tolerance": 1e-7,
            "minimum_margin_698": round(minimum698, 12),
            "minimum_margin_714": round(minimum714, 12), "regime_counts": counts}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=7)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    output = json.dumps(run(args.max_n), indent=2) + "\n"
    if args.out:
        args.out.write_text(output)
    else:
        print(output, end="")
