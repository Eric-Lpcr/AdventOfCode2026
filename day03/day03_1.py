from collections import defaultdict, namedtuple
from itertools import combinations

from test import maps1, maps2, maps1_2, maps5, maps6, maps196


def find_trees(line_index, line):
    return (column_index + line_index * 1j for column_index, position in enumerate(line) if position == '#')

# def count_squares(forest):
#     count_aligned = count_all = 0
#     squares = set()
#     for tree1, tree2 in combinations(forest, 2):
#         side1 = tree2 - tree1
#         side2 = side1 * 1j  # rotate 90°
#         tree3 = tree2 + side2
#         if tree3 in forest:
#             side3 = side2 * 1j
#             tree4 = tree3 + side3
#             if tree4 in forest:
#                 count_all += 1
#                 squares.add(frozenset({tree1, tree2, tree3, tree4}))
#                 if side1.real == 0 or side1.imag == 0:  # aligned square implies side is vertical or horizontal
#                     count_aligned += 1
#
#     return count_aligned // 2, count_all // 2, squares


def count_squares(forest):
    centers = defaultdict(list)
    Segment = namedtuple('Segment', 'p1 p2')

    for tree1, tree2 in combinations(forest, 2):
        midpoint = (tree1 + tree2) / 2
        centers[midpoint].append(Segment(tree1, tree2))

    count_aligned = count_all = 0
    for segments in centers.values():
        for segment1, segment2 in combinations(segments, 2):  # square diagonals cross on their midpoint
            v1 = segment1.p2 - segment1.p1  # diagonal vectors
            v2 = segment2.p2 - segment2.p1
            if abs(v1) == abs(v2) and (v1 * v2.conjugate()).real == 0:  # diagonals are same length and orthogonal
                count_all += 1
                side = segment1.p1 - segment2.p1
                if side.real == 0 or side.imag == 0:  # aligned square implies side is vertical or horizontal
                    count_aligned += 1

    return count_aligned, count_all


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

    result1, result2 = count_squares(forest)

    if expected1 is not None:
        print(f"Part 1: number of aligned squares is {result1}")
        assert result1 == expected1

    if expected2 is not None:
        print(f"Part 2: total number of squares is {result2}")
        assert result2 == expected2


def main():
    for m in maps1:
        solve_problem(m, 1, None)
    for m in maps2:
        solve_problem(m, 2, None)
    for m in maps1_2:
        solve_problem(m, None, 1)
    for m in maps5:
        solve_problem(m, None, 5)
    for m in maps6:
        solve_problem(m, None, 6)
    for m in maps196:
        solve_problem(m, None, 196)

    solve_problem('input.txt', 303, 1147)


if __name__ == '__main__':
    main()
