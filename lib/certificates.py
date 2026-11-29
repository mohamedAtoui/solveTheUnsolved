"""Exact exhaustive certificates for small domination problems.

A witness proves an upper bound. Minimum-size claims additionally enumerate all
smaller subsets; no floating point or ILP solver is used by this verifier.
"""
from itertools import combinations

import networkx as nx


def covers(graph, selected, total=False):
    covered = set()
    for vertex in selected:
        if vertex not in graph:
            return False
        covered.update(graph[vertex])
        if not total:
            covered.add(vertex)
    return covered == set(graph)


def certify(graph, total=False):
    if len(graph) > 16:
        raise ValueError("exhaustive certificate limit is 16 vertices")
    graph = nx.convert_node_labels_to_integers(graph)
    for size in range(len(graph) + 1):
        for selected in combinations(graph, size):
            if covers(graph, selected, total):
                return {"graph6": nx.to_graph6_bytes(graph, header=False).decode().strip(),
                        "total": total, "minimum": size, "witness": list(selected)}
    raise ValueError("no total dominating set exists")


def verify(certificate):
    graph = nx.from_graph6_bytes(certificate["graph6"].encode())
    if len(graph) > 16:
        raise ValueError("exhaustive certificate limit is 16 vertices")
    witness = certificate["witness"]
    if type(certificate["total"]) is not bool or type(certificate["minimum"]) is not int:
        return False
    if len(set(witness)) != len(witness) or len(witness) != certificate["minimum"]:
        return False
    if not covers(graph, witness, certificate["total"]):
        return False
    return not any(covers(graph, subset, certificate["total"])
                   for size in range(len(witness)) for subset in combinations(graph, size))
