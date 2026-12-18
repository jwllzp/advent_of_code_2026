# https://adventofcode.com/2026/day/5


from collections import deque
import re
from itertools import combinations_with_replacement, permutations

from days.runner import run


class Microwave:
    def __init__(
        self,
        buttons: str,
    ) -> None:
        self.buttons = buttons.split()
        self.actions = {b: self._parse_button(b) for b in self.buttons}
        self.display = "0"

    def _parse_button(
        self,
        button: str,
    ):
        if re.fullmatch(r"\[\d\]", button):
            return self._make_single_digit(button[1:-1])
        elif re.fullmatch(r"\[\*\d\]", button):
            return self._make_multiply(button[-2])
        elif re.fullmatch(r"\[\/\d\]", button):
            return self._make_divide(button[-2])
        elif re.fullmatch(r"\[\d\-\>\d]", button):
            return self._make_replace(button[1:-1])
        elif re.fullmatch(r"\[oct\]", button):
            return self._make_octify()
        elif re.fullmatch(r"\[bksp\]", button):
            return self._make_backspace()
        else:
            raise ValueError(f"Couldn't parse: {button}")

    def _make_single_digit(
        self,
        number: str,
    ):
        def single_digit():
            if self.display == "0":
                self.display = number
            else:
                if len(new := self.display + number) <= 4:
                    self.display = new

        return single_digit

    def _make_multiply(
        self,
        number: str,
    ):
        def multiply():
            if len(new := str(int(self.display) * int(number))) <= 4:
                self.display = new

        return multiply

    def _make_divide(
        self,
        number: str,
    ):
        def divide():
            if len(new := str(int(self.display) // int(number))) <= 4:
                self.display = new

        return divide

    def _make_replace(
        self,
        number: str,
    ):
        a, b = number.split("->")

        def replace():
            self.display = self.display.replace(a, b)

        return replace

    def _make_octify(
        self,
    ):
        def octify():
            if len(new := oct(int(self.display))[2:]) <= 4:
                self.display = new

        return octify

    def _make_backspace(
        self,
    ):
        def backspace():
            if len(self.display) > 1:
                self.display = self.display[:-1]
            else:
                self.display = "0"

        return backspace

    def push_button(
        self,
        button: str,
    ):
        self.actions[button]()
        self.display = self.display.lstrip("0") or "0"

    def push_buttons(
        self,
        buttons: tuple[str, ...],
    ):
        for button in buttons:
            self.push_button(button)

    def get_display(
        self,
    ) -> int:
        return int(self.display)

    def reset_display(
        self,
    ):
        self.display = "0"

    def find_numbers1(
        self,
        max_pushes: int,
    ):
        self.numbers = {}
        for i in range(1, max_pushes + 1):
            for buttons_comb in combinations_with_replacement(self.buttons, i):
                for buttons_perm in permutations(buttons_comb):
                    self.push_buttons(buttons_perm)
                    if (value := self.get_display()) not in self.numbers:
                        self.numbers[value] = buttons_perm
                    self.reset_display()

    def find_numbers2(
        self,
    ):
        queue = deque([self.display])
        seen = set()
        nodes = {"0"}
        while queue:
            node = queue.popleft()
            for button in self.buttons:
                self.display = node

                if (node, button) in seen:
                    continue
                seen.add((node, button))

                self.push_button(button)

                if self.display not in nodes:
                    queue.append(self.display)
                nodes.add(self.display)

        return {int(i) for i in nodes}

def parse(
    text: str,
):
    pass


def part1(
    text: str,
) -> int:
    microwave = Microwave(text)
    microwave.find_numbers1(3)
    return sum(microwave.numbers.keys())


def part2(
    text: str,
) -> int:
    microwave = Microwave(text)
    return sum(microwave.find_numbers2())


if __name__ == "__main__":
    run(__file__, part1, part2)
