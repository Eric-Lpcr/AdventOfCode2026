import math
from collections import Counter


def find_most_occurring_item(data):
    occurrences = Counter(data)
    return [k for k, _ in occurrences.most_common(3)]


def solve_problem(filename, expected1=None, expected2=None):
    print(f'--------- {filename}')

    data = (int(line) for line in open(filename))

    result1 = math.prod(find_most_occurring_item(data))
    print(f"Part 1: product of three most occurring items is {result1}")
    if expected1 is not None:
        assert result1 == expected1

    if expected2 is not None:
        result2 = None
        print(f"Part 2: calibration values sum is {result2}")
        assert result2 == expected2


def main():
    solve_problem('test.txt', 186276, None)
    solve_problem('input.txt', 281965740, None)


if __name__ == '__main__':
    main()
