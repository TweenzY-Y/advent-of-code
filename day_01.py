import heapq
import collections
import math

INPUT_FILE_PATH = './inputs/1.txt'
TOP_COUNT = 3


def read_numbers(path: str) -> list[int]:
    with open(path) as file:
        values = file.read().split()

        return [int(value) for value in values]


def find_most_common(occurrences: collections.Counter[int], count: int) -> list[int]:
    return heapq.nlargest(count, occurrences, key=occurrences.get)


def find_least_common(occurrences: collections.Counter[int], count: int) -> list[int]:
    return heapq.nsmallest(count, occurrences, key=occurrences.get)


def main() -> None:
    numbers = read_numbers(INPUT_FILE_PATH)
    occurrences = collections.Counter(numbers)

    most_common = find_most_common(occurrences, TOP_COUNT)
    least_common = find_least_common(occurrences, TOP_COUNT)

    print(math.prod(most_common), math.prod(least_common))


if __name__ == '__main__':
    main()