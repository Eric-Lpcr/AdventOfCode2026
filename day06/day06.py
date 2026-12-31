from collections import defaultdict, deque, namedtuple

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


def solve_problem(filename, expected1=None, expected2=None):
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
        result2 = None
        print(f"Part 2:  is {result2}")
        assert result2 == expected2


def main():
    solve_problem('test.txt', 6, None)
    solve_problem('input.txt', 596, None)


if __name__ == '__main__':
    main()
