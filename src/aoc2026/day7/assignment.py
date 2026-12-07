from collections import deque
from functools import cache


import re
from pathlib import Path

import networkx as nx
import numpy as np


def read_graph(file_path: Path) -> nx.Graph:
    graph = nx.Graph()

    with open(file_path) as f:
        for i, line in enumerate(f):
            line = line.strip()

            if not line:
                continue

            equation = i

            if match := re.fullmatch(
                    r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)", line
            ):
                node, x, y = match.groups()
                terms = [(node, 1.0)]
                offset = (int(x), int(y))

            elif match := re.fullmatch(
                    r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line
            ):
                node, dx, dy, reference = match.groups()
                terms = [(node, 1.0), (reference, -1.0)]
                offset = (int(dx), int(dy))

            elif match := re.fullmatch(
                    r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
            ):
                node, first, second = match.groups()
                terms = [
                    (node, 1.0),
                    (first, -0.5),
                    (second, -0.5),
                ]
                offset = (0, 0)

            else:
                raise ValueError(f"Unknown instruction: {line}")

            graph.add_node(
                equation,
                offset=offset,
                bipartite=1,
            )

            for node, coefficient in terms:
                graph.add_node(node, bipartite=0)

                previous = graph.get_edge_data(
                    equation, node, {}
                ).get("coefficient", 0.0)

                graph.add_edge(
                    equation,
                    node,
                    coefficient=previous + coefficient,
                )

    return graph

def find_location(
    graph: nx.Graph,
    target: str,
) -> tuple[float, float]:
    component = nx.node_connected_component(graph, target)
    subgraph = graph.subgraph(component)

    locations = [
        node
        for node, data in subgraph.nodes(data=True)
        if data["bipartite"] == 0
    ]

    equations = [
        node
        for node, data in subgraph.nodes(data=True)
        if data["bipartite"] == 1
    ]

    indices = {
        node: i for i, node in enumerate(locations)
    }

    a = np.zeros((len(equations), len(locations)))
    b = np.zeros((len(equations), 2))

    for i, equation in enumerate(equations):
        b[i] = subgraph.nodes[equation]["offset"]

        for node, edge in subgraph[equation].items():
            a[i, indices[node]] = edge["coefficient"]

    solution, _, _, _ = np.linalg.lstsq(a, b, rcond=None)

    if not np.allclose(a @ solution, b):
        raise ValueError("Inconsistent location instructions")

    # Verify that the target has a unique solution.
    target_vector = np.zeros(len(locations))
    target_vector[indices[target]] = 1.0

    weights, _, _, _ = np.linalg.lstsq(
        a.T, target_vector, rcond=None
    )

    if not np.allclose(a.T @ weights, target_vector):
        raise ValueError(f"Location {target} is not uniquely determined")

    x, y = solution[indices[target]]

    return round(float(x)), round(float(y))

if __name__ == '__main__':
    graph = read_graph('./input.txt')
    result1 = find_location(graph, "SHOVEL")
    print(result1)
    result2 = find_location(graph, "X")
    print(result2)