from pathlib import Path
import networkx as nx
import numpy as np

script_dir = Path(__file__).resolve().parent


def read_input(test: bool) -> list[str]:
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        connections = [line.strip() for line in file]
    return connections


def create_graph(connections: list[str]) -> nx.Graph:
    G = nx.Graph()
    for connection in connections:
        base, targets = connection.split('-')
        base = int(base)
        targets = map(int, targets.split(','))
        for target in targets:
            G.add_edge(base, target)
    return G


def part1(test: bool = False):
    connections = read_input(test=test)
    G = create_graph(connections)

    while True:
        neighbor_counts = dict(G.degree())
        edge_nodes = [n for n in neighbor_counts if neighbor_counts[n] < 4]
        [G.remove_node(n) for n in edge_nodes]
        if len(G.nodes) == 1:
            print(list(G.nodes)[0])
            break


def triangulate(G: nx.Graph, set_coords: dict[int, tuple[int, int]], target_node: int) -> list[tuple[int, int]]:
    coords = []
    dists = []
    for id, coord in set_coords.items():
        dist = nx.shortest_path_length(G, source=id, target=target_node)
        coords.append(coord)
        dists.append(dist)

    u_bounds = []
    v_bounds = []
    for (x, y), d in zip(coords, dists):
        u = x + y
        v = x - y
        u_bounds.append((u - d, u + d))
        v_bounds.append((v - d, v + d))

    u_min = max(b[0] for b in u_bounds)
    u_max = min(b[1] for b in u_bounds)
    v_min = max(b[0] for b in v_bounds)
    v_max = min(b[1] for b in v_bounds)

    if u_min > u_max or v_min > v_max:
        return []

    candidates = {
        (u, v)
        for u in (u_min, u_max)
        for v in range(v_min, v_max + 1)
    } | {
        (u, v)
        for v in (v_min, v_max)
        for u in range(u_min, u_max + 1)
    }

    solutions = []
    for u, v in candidates:
        if (u - v) % 2 == 1:
            continue

        x = (u + v) // 2
        y = (u - v) // 2

        if all(abs(x - ax) + abs(y - ay) == d for (ax, ay), d in zip(coords, dists)):
            solutions.append((x, y))

    return sorted(solutions)


def part2(test: bool = False):
    if test:
        set_coords = {
            1: (11, 20),
            2: (10, 22),
            3: (12, 20),
        }
        target = 7
    else:
        set_coords = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }
        target = 2026
    
    connections = read_input(test=test)
    G = create_graph(connections)

    solutions = triangulate(G, set_coords, target)
    if len(solutions) == 1:
        print(solutions[0])
        return

    # There is not a unique solution from direct triangulation, find corner coords first:
    def identify_corners():
        corner_candidates = dict()
        neighbor_counts = dict(G.degree())
        corner_nodes = [n for n in neighbor_counts if neighbor_counts[n] == 2]
        for n in corner_nodes:
            corner_candidates[n] = triangulate(G, set_coords, n)

        origin = corner_nodes[0]
        dists = [nx.shortest_path_length(G, source=c, target=origin) for c in corner_nodes[1:]]
        square_l = max(dists) // 2
        opp_corner = corner_nodes[np.argmax(dists) + 1]
        corner_nodes.remove(origin)
        corner_nodes.remove(opp_corner)
        adj_a, adj_b = corner_nodes

        for x1, y1 in corner_candidates[origin]:
            for x2, y2 in corner_candidates[opp_corner]:
                if abs(x2 - x1) != square_l or abs(y2 - y1) != square_l:
                    continue
                if (x1, y2) in corner_candidates[adj_a] and (x2, y1) in corner_candidates[adj_b]:
                    set_coords.update({
                        origin: (x1, y1),
                        opp_corner: (x2, y2),
                        adj_a: (x1, y2),
                        adj_b: (x2, y1),
                    })
                    return
                elif (x1, y2) in corner_candidates[adj_b] and (x2, y1) in corner_candidates[adj_a]:
                    set_coords.update({
                        origin: (x1, y1),
                        opp_corner: (x2, y2),
                        adj_b: (x1, y2),
                        adj_a: (x2, y1),
                    })
                    return
        raise ValueError("No valid corner solutions")

    identify_corners()

    solutions = triangulate(G, set_coords, target)
    assert len(solutions) == 1, "Still more than 1 solution"
    print(solutions[0])


if __name__ == "__main__":
    test = True

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
