from collections import Counter
from itertools import chain, tee


def pairwise(iterable):
    "s -> (s0,s1), (s1,s2), (s2, s3), ..."
    a, b = tee(iterable)
    next(b, None)
    return zip(a, b)


class Pattern:
    def __init__(self, pattern):
        self.pattern = pattern
        self.max_step = len(pattern)
        self.positions = dict((v, k) for k, v in enumerate(self.pattern))

    def compute_step_distance(self, from_waypoint, to_waypoint):
        distance = self.positions[to_waypoint] - self.positions[from_waypoint]
        if distance <= 0:
            distance += self.max_step
        return distance

    def compute_distance(self, program, starting_point=None):
        if starting_point is None:
            starting_point = self.pattern[0]
        steps = Counter(pairwise(chain(list(starting_point), program)))
        distances = (self.compute_step_distance(p1, p2) * count for (p1, p2), count in steps.items())
        return sum(distances)


def solve_problem(filename, expected1=None, expected2=None):
    print(f'--------- {filename}')

    if filename.endswith('.txt'):
        with open(filename) as f:
            program = f.readline()
    else:
        program = filename

    pattern = Pattern('roygbv')

    result1 = pattern.compute_distance(program)
    print(f"Part 1: distance is {result1}")
    if expected1 is not None:
        assert result1 == expected1

    if expected2 is not None:
        result2 = None
        print(f"Part 2:  is {result2}")
        assert result2 == expected2


def main():
    solve_problem('roygbv', 11, None)
    solve_problem('vbgyor', 30, None)
    solve_problem('vvvvvv', 35, None)
    solve_problem('input.txt', 3400, None)


if __name__ == '__main__':
    main()
