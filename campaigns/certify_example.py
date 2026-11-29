"""Generate or verify an exact finite product-domination example."""
import argparse
import json
from pathlib import Path
import networkx as nx
from lib.certificates import certify, verify


def example():
    g, h = nx.path_graph(2), nx.path_graph(3)
    return {"scope": "single finite example; not a proof of the conjecture",
            "factor_graph6": [nx.to_graph6_bytes(x, header=False).decode().strip() for x in (g, h)],
            "cartesian_total": certify(nx.cartesian_product(g, h), total=True),
            "tensor_domination": certify(nx.tensor_product(g, h))}


def verify_example(bundle):
    g, h = [nx.from_graph6_bytes(x.encode()) for x in bundle["factor_graph6"]]
    for graph, key, total in ((nx.cartesian_product(g, h), "cartesian_total", True),
                              (nx.tensor_product(g, h), "tensor_domination", False)):
        certificate = bundle[key]
        expected = nx.to_graph6_bytes(nx.convert_node_labels_to_integers(graph), header=False).decode().strip()
        if certificate["graph6"] != expected or certificate["total"] != total or not verify(certificate):
            return False
    return bundle["cartesian_total"]["minimum"] >= bundle["tensor_domination"]["minimum"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.verify:
        if not verify_example(json.loads(args.verify.read_text())):
            raise SystemExit("invalid certificate")
        print("Exact finite certificate verified.")
    else:
        output = json.dumps(example(), indent=2) + "\n"
        if args.out:
            args.out.write_text(output)
        else:
            print(output, end="")
