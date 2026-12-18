import math

from collections import Counter as _Counter
from operator import itemgetter as _itemgetter
import heapq as _heapq


# inspired from Counter.most_common
class Counter(_Counter):
    def least_common(self, n=None):
        """List the n least common elements and their counts from the least
        common to the most.  If n is None, then list all element counts.

        >>> Counter('abracadabra').least_common(3)
        [('c', 1), ('d', 1), ('b', 2)]

        """
        # Emulate Bag.sortedByCount from Smalltalk
        if n is None:
            return sorted(self.items(), key=_itemgetter(1), reverse=False)
        return _heapq.nsmallest(n, self.items(), key=_itemgetter(1))


def find_most_occurring_items(counter, n):
    return (item for item, _ in counter.most_common(n))


def find_least_occurring_items(counter, n):
    return (item for item, _ in counter.least_common(n))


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
