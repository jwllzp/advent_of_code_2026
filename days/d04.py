# https://adventofcode.com/2026/day/4

from days.runner import run


def parse(text: str) -> list[str]:
    return text.strip().split("\n")

def get_shortest_sequence(code: str) -> int:
    return 0

def part1(text: str) -> int:
    codes = parse(text)
    return sum(get_shortest_sequence(code) for code in codes)

def part2(text: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    run(__file__, part1, part2)
