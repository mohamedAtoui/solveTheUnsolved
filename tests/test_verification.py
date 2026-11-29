from copy import deepcopy
import networkx as nx
import pytest
from campaigns.certify_example import example, verify_example
from campaigns.verify_chains import run, check_graph
from lib import invariants as inv


@pytest.mark.parametrize("graph,alpha,gamma,chi,z", [
    (nx.path_graph(4), 2, 2, 2, 1),
    (nx.complete_graph(4), 1, 1, 4, 3),
    (nx.cycle_graph(5), 2, 2, 3, 2),
    (nx.petersen_graph(), 4, 3, 3, 5),
])
def test_known_graph_invariants(graph, alpha, gamma, chi, z):
    assert inv.independence_number(graph) == alpha
    assert inv.domination_number(graph) == gamma
    assert inv.chromatic_number(graph) == chi
    assert inv.zero_forcing_number(graph) == z


def test_numerical_chain_regression():
    report = run(5)
    assert report["graphs_checked"] == 30
    assert report["minimum_margin_698"] >= -1e-7
    assert check_graph(nx.complete_graph(8))["regimes"]["regular"]


def test_exact_certificate_and_tampering():
    bundle = example()
    assert verify_example(bundle)
    altered = deepcopy(bundle)
    altered["tensor_domination"]["minimum"] += 1
    assert not verify_example(altered)
    altered = deepcopy(bundle)
    altered["factor_graph6"][0] = nx.to_graph6_bytes(nx.path_graph(3), header=False).decode().strip()
    assert not verify_example(altered)
