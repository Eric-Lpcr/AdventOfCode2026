from collections import defaultdict, deque, namedtuple
from itertools import chain

PathDistance = namedtuple('PathDistance', 'path distance')


def shortest_path(grid, from_node, to_node, distance_limit=None):
    if from_node == to_node:
        return PathDistance([from_node], 0)

    queue = deque()
    queue.append(from_node)
    distances = {from_node: 0}
    parents = {from_node: None}

    while queue:
        current_node = queue.popleft()
        for neighbor in grid[current_node]:
            if neighbor not in distances:
                distances[neighbor] = distances[current_node] + 1
                parents[neighbor] = current_node
                if neighbor == to_node:
                    path = []
                    node = to_node
                    while node is not None:
                        path.append(node)
                        node = parents[node]
                    path.reverse()
                    return PathDistance(path, distances[to_node])
                if distance_limit and distances[neighbor] >= distance_limit:
                    continue
                queue.append(neighbor)

    return PathDistance(None, None)


def find_center(grid):
    corners = [node for node, neighbors in grid.items() if len(neighbors) == 2]
    side_length = min(shortest_path(grid, corners[0], corner).distance for corner in corners[1:-1])

    for node, neighbors in grid.items():
        if len(neighbors) != 4:  # center can't be a corner or a side node
            continue
        # center is side_length manhattan distant from all corners
        if all(shortest_path(grid, corner, node, distance_limit=side_length).distance == side_length
               for corner in corners):
            return node

    return None


def find_coordinates(node_to_place, grid, ref_positions):
    corners = [node for node, neighbors in grid.items() if len(neighbors) == 2]
    corner1 = corners[0]
    corner_distances = {corner: shortest_path(grid, corner1, corner).distance for corner in corners[1:-1]}
    corner2, side_length = min(corner_distances.items(), key=lambda item: item[1])
    ref_nodes = list(ref_positions.keys())
    ref_node0 = ref_nodes[0]

    positions = dict()
    for node in chain(ref_nodes, [node_to_place]):
        d1 = shortest_path(grid, node, corner1).distance            # Compute node pos:      C node(x, y)
        d2 = shortest_path(grid, node, corner2).distance            # AC and BC are          |
        y = (d1 + d2 - side_length) // 2                            # grid short paths       |
        x = d1 - y                                                  # corner1(0, 0) A--------.------B corner2(side, 0)
        positions[node] = (x, y)

    for flip in range(2):
        for rotation in range(4):
            # translate grid to fix first ref_node
            p, ref_p = positions[ref_node0], ref_positions[ref_node0]
            tx, ty = ref_p[0] - p[0], ref_p[1] - p[1]
            positions = {node: (x+tx, y+ty) for node, (x, y) in positions.items()}

            if all(positions[ref_node] == ref_positions[ref_node] for ref_node in ref_nodes[1:]):
                return positions[node_to_place]

            # rotate
            positions = {node: (-y, x) for node, (x, y) in positions.items()}

        # flip
        positions = {node: (x, -y) for node, (x, y) in positions.items()}

    return None, None


def solve_problem(filename, expected1=None, expected2=None, positions2=None):
    print(f'--------- {filename}')

    grid = defaultdict(set)

    with open(filename) as f:
        for line in f.readlines():
            node, neighbors = line.strip().split('-')
            node = int(node)
            for neighbor in neighbors.split(','):
                neighbor = int(neighbor)
                grid[node].add(neighbor)
                grid[neighbor].add(node)

    if expected1 is not None:
        result1 = find_center(grid)
        print(f"Part 1: center is {result1}")
        assert result1 == expected1

    if expected2 is not None:
        node_to_place, expected2 = expected2
        result2 = find_coordinates(node_to_place, grid, positions2)
        print(f"Part 2: {node_to_place} position is {result2}")
        assert result2 == expected2


def main():
    solve_problem('test.txt', 6, (7, (12, 22)),
                  {1: (11, 20), 2: (10, 22), 3: (12, 20)})
    solve_problem('input.txt', 596, (2026, (46, 58)),
                  {1: (47, 30), 2: (29, 59), 3: (56, 35)})


if __name__ == '__main__':
    main()
