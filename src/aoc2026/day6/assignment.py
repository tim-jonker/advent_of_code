import networkx as nx
import math

def read_graph(file_name):
    graph = nx.Graph()
    with open(file_name) as f:
        for _, line in enumerate(f):
            splitted = line.split("-", 1)
            from_node = int(splitted[0])
            for to_node in splitted[1].split(","):
                graph.add_edge(from_node, int(to_node))
    return graph


def assignment1(graph: nx.Graph):
    graph_size = math.sqrt(len(graph))
    nodes_with_two_connections = [n for n in graph.nodes if graph.degree(n) == 2]
    options = set(graph.nodes)
    while len(options) > 1 and nodes_with_two_connections:
        node = nodes_with_two_connections.pop()
        nodes_at_distance = nx.descendants_at_distance(graph, source=node, distance=int(graph_size - 1))
        options &= nodes_at_distance
    return options.pop()


def get_optional_coordinates(start: tuple[int, int], distance: int)-> set[tuple[int, int]]:
    options = set()
    for right in range(distance, -1, -1):
        down = distance - right
        options.add((start[0] + right, start[1] + down))
        options.add((start[0] + right, start[1] + -down))
        options.add((start[0] + -right, start[1] + down))
        options.add((start[0] + -right, start[1] + -down))
    return options


def all_coordinate_options(graph: nx.Graph, known_coordinates: dict[int, tuple[int, int]], destination: int):
    """Answer is any of these if 2026 is the destination, but gave 17 options."""
    options = set()
    for node, coordinates in known_coordinates.items():
        distance = int(nx.shortest_path_length(graph, node, destination))
        optional_coordinates = get_optional_coordinates(coordinates, distance)
        if not options:
            options = optional_coordinates
        else:
            options &= optional_coordinates
    return options


def assignment2(graph: nx.Graph, known_coordinates: dict[int, tuple[int, int]], destination: int):
    """Idea was to find the positions of the corners as we know they are orthogonal and have a distance of 40 between them.
    But turned out my second tried option was correct and didnt feel like trying anymore"""
    corners = [n for n in graph.nodes if graph.degree(n) == 2]
    corner_options = {
        corner_point: all_coordinate_options(graph, known_coordinates=known_coordinates, destination=corner_point)
        for corner_point in corners
    }
    x_options = {c[0] for remaining_corner in corners[1:] for c in corner_options[remaining_corner]}
    y_options = {c[1] for remaining_corner in corners[1:] for c in corner_options[remaining_corner]}

    options_corner0 = [c for c in corner_options[corners[0]] if c[0] in x_options and c[1] in y_options]

    return 0

if __name__ == '__main__':
    graph = read_graph('./input.txt')
    result1 = assignment1(graph)
    known_coordinates = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }
    print(all_coordinate_options(graph, known_coordinates=known_coordinates, destination=2026))
    result2 = assignment2(graph, known_coordinates, 2026)
    print(f"Result: {result1}, Result2: {result2}")