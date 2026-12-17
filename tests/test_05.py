from days import d05 as day

EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


def test_part1():
    assert day.part1(EXAMPLE) == 4268


def test_part2():
    assert day.part2(EXAMPLE) == 0  # TODO: example answer
