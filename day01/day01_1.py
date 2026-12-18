import math
from collections import Counter
from operator import itemgetter
import heapq


def find_most_occurring_items(counter, n):
    return map(itemgetter(0), counter.most_common(n))


def find_least_occurring_items(counter, n):
    least_items = heapq.nsmallest(n, counter.items(), key=itemgetter(1))  # inspired from Counter.most_common
    return map(itemgetter(0), least_items)


def solve_problem(filename, expected1=None, expected2=None):
    print(f'--------- {filename}')

    with open(filename) as f:
        counter = Counter(int(line) for line in f)

    if expected1 is not None:
        result1 = math.prod(find_most_occurring_items(counter, 3))
        print(f"Part 1: product of three most occurring items is {result1}")
        assert result1 == expected1

    if expected2 is not None:
        result2 = math.prod(find_least_occurring_items(counter, 3))
        print(f"Part 2: product of three least occurring items is {result2}")
        assert result2 == expected2


def main():
    solve_problem('test.txt', 186276, 193050)
    solve_problem('input.txt', 281965740, 143638748)


if __name__ == '__main__':
    main()
