# https://adventofcode.com/2026/day/17

from pathlib import Path


def parse(text: str):
    raise NotImplementedError


def part1(text: str) -> int:
    raise NotImplementedError


def part2(text: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    day = Path(__file__).stem
    text = (Path(__file__).parent.parent / "inputs" / f"{day}.txt").read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
