from days import d02 as day

EXAMPLE = """\
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
"""


def test_part1():
    EXAMPLE = "obbvb"
    assert day.part1(EXAMPLE) == 16  # TODO: example answer

    EXAMPLE = "roygbv"
    assert day.part1(EXAMPLE) == 11  # TODO: example answer

    EXAMPLE = "vbgyor"
    assert day.part1(EXAMPLE) == 30  # TODO: example answer

    EXAMPLE = "vvvvvv"
    assert day.part1(EXAMPLE) == 35  # TODO: example answer


def test_part2():
    EXAMPLE = "rybryb"
    assert day.part2(EXAMPLE) == 32  # TODO: example answer

    EXAMPLE = "vrvbvg"
    assert day.part2(EXAMPLE) == 33  # TODO: example answer

    EXAMPLE = "groovyyoyo"
    assert day.part2(EXAMPLE) == 55  # TODO: example answer

    EXAMPLE = "roygbvroygbvroygbv"
    assert day.part2(EXAMPLE) == 103  # TODO: example answer
