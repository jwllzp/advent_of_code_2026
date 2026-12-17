# https://adventofcode.com/2026/day/3

from dataclasses import dataclass
from itertools import combinations

from days.runner import run


@dataclass
class Point:
    x: int
    y: int


def parse(
    text: str,
) -> list[Point]:
    lines = text.strip().split("\n")
    max_y = len(lines) - 1
    forest = []
    for i, line in enumerate(lines):
        y = max_y - i
        for x, char in enumerate(line):
            if char == "#":
                forest.append(Point(x, y))

    return forest


def sort_points(
    points: list[Point],
) -> list[Point]:
    return sorted(points, key=lambda p: (p.x, p.y))


def is_square(
    sorted_points: list[Point],
) -> bool:
    p1, p2, p3, p4 = sorted_points
    if p1.x != p2.x:
        return False

    l = p2.y - p1.y
    if Point(p1.x + l, p1.y) != p3:
        return False

    if Point(p3.x, p3.y + l) != p4:
        return False

    return True


def part1(
    text: str,
) -> int:
    points = parse(text)
    occupied = {(p.x, p.y) for p in points}

    total_squares = 0
    for p1, p2 in combinations(points, 2):
        if p1.x != p2.x:
            continue
        lo, hi = sorted((p1.y, p2.y))
        l = hi - lo
        if (p1.x + l, lo) in occupied and (p1.x + l, hi) in occupied:
            total_squares += 1

    return total_squares


def part2(
    text: str,
) -> int:
    points = parse(text)
    occupied = {(p.x, p.y) for p in points}

    total_squares = 0
    for p1, p2 in combinations(points, 2):
        if p1.x == p2.x:
            lo, hi = sorted((p1.y, p2.y))
            l = hi - lo
            d_total_squares = (p1.x + l, lo) in occupied and (p1.x + l, hi) in occupied
        else:
            p_left, p_right = sorted((p1, p2), key=lambda p: p.x)
            dx = p_right.x - p_left.x
            dy = p_right.y - p_left.y
            p3 = Point(p_left.x + dy, p_left.y - dx)
            p4 = Point(p_right.x + dy, p_right.y - dx)
            d_total_squares = dy > 0 and p3 in points and p4 in points

        total_squares += d_total_squares

    return total_squares


if __name__ == "__main__":
    run(__file__, part1, part2)
