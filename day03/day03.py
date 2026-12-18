from collections import defaultdict, namedtuple
from itertools import combinations

from test import maps1, maps2


def find_trees(line_index, line):
    trees = []
    for column_index, position in enumerate(line):
        if position == '#':
            trees.append(column_index + line_index * 1j)  # complex coordinate
    return trees


def count_squares(forest):
    centers = defaultdict(list)
    Segment = namedtuple('Segment', 'p1 p2')

    for tree1, tree2 in combinations(forest, 2):
        center = (tree1 + tree2) / 2
        centers[center].append(Segment(tree1, tree2))

    count = 0
    # squares = []
    for center, segments in centers.items():
        for segment1, segment2 in combinations(segments, 2):  # square diagonals cross on their midpoint
            v1 = segment1.p2 - segment1.p1
            v2 = segment2.p2 - segment2.p1
            if abs(v1) == abs(v2) and (v1/v2).real == 0:  # diagonals are same length and orthogonal
                side = segment1.p1 - segment2.p1
                if side.real == 0 or side.imag == 0:  # aligned square implies side is vertical or horizontal
                    count += 1
                    # squares.append((segment1, segment2))
    return count


def solve_problem(filename, expected1=None, expected2=None):
    print(f'--------- {filename}')

    forest = []
    if isinstance(filename, list):
        for line_index, line in enumerate(filename):
            forest.extend(find_trees(line_index, line))
    else:
        with open(filename) as f:
            for line_index, line in enumerate(f.readlines()):
                forest.extend(find_trees(line_index, line))

    result1 = count_squares(forest)
    print(f"Part 1: number of squares is {result1}")
    if expected1 is not None:
        assert result1 == expected1

    if expected2 is not None:
        result2 = None
        print(f"Part 2:  is {result2}")
        assert result2 == expected2


def main():
    for m in maps1:
        solve_problem(m, 1, None)
    for m in maps2:
        solve_problem(m, 2, None)

    solve_problem('input.txt', 303, None)


if __name__ == '__main__':
    main()
