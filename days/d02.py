# https://adventofcode.com/2026/day/2

from collections import Counter
from itertools import cycle

from days.runner import run


def parse(
    text: str,
):
    return text.strip()


def part1(
    text: str,
) -> int:
    program = parse(text)
    path = cycle("oygbvr")
    distance = 0
    for color in program:
        while (next_c := next(path)) != color:
            distance += 1
        distance += 1

    return distance


def compute_max_distances(
    path: str,
) -> dict[str, list[tuple[str, int]]]:
    max_distances = {i: [] for i in path}
    total_distance = len(path)
    for i in range(total_distance):
        key = path[i]
        path_ahead = path[: i + 1][::-1] + path[i + 1 : :][::-1]
        distance = total_distance
        for c in path_ahead:
            max_distances[key].append((c, distance))
            distance -= 1

    return max_distances


def part2(
    text: str,
) -> int:
    program = parse(text)
    lights = "roygbv"
    max_distances = compute_max_distances(lights)
    available_colors = Counter(program)

    current_color = "r"
    max_program = []
    total_distance = 0
    while len(available_colors.keys()) > 0:
        for farthest_color, distance in max_distances[current_color]:
            if farthest_color in available_colors:
                total_distance += distance

                current_color = farthest_color
                max_program.append(current_color)

                available_colors[current_color] -= 1
                if available_colors[current_color] == 0:
                    available_colors.pop(current_color)

                break

    return total_distance


if __name__ == "__main__":
    run(__file__, part1, part2)
