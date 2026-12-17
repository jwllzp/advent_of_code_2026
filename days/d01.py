# https://adventofcode.com/2026/day/1

from collections import Counter
from math import prod

from days.runner import run


def parse(
    text: str,
):
    lines = text.strip().split("\n")
    return [int(l) for l in lines]


def part1(
    text: str,
) -> int:
    parsed = parse(text)
    counter = Counter(parsed)
    top3 = [i[0] for i in counter.most_common()[:3]]

    return prod(top3)


def part2(
    text: str,
) -> int:
    parsed = parse(text)
    counter = Counter(parsed)
    least3 = [i[0] for i in counter.most_common()[-3:]]

    return prod(least3)


if __name__ == "__main__":
    run(__file__, part1, part2)
