from pathlib import Path
from abc import ABC, abstractmethod
from itertools import product

script_dir = Path(__file__).resolve().parent


class Button(ABC):
    @abstractmethod
    def press(self, current: int) -> int:
        pass


class NumberButton(Button):
    def __init__(self, val: int):
        self.val = val

    def press(self, current: int) -> int:
        if current == 0:
            return self.val
        return current * 10 + self.val


class MultButton(Button):
    def __init__(self, val: int):
        self.val = val

    def press(self, current: int) -> int:
        return current * self.val


class DivButton(Button):
    def __init__(self, val: int):
        self.val = val

    def press(self, current: int) -> int:
        return current // self.val


class ReplaceButton(Button):
    def __init__(self, old: int, new: int):
        self.old = str(old)
        self.new = str(new)

    def press(self, current: int) -> int:
        return int(str(current).replace(self.old, self.new))


class OctButton(Button):
    def press(self, current: int) -> int:
        return int(f"{current:o}")


class BackspaceButton(Button):
    def press(self, current: int) -> int:
        return current // 10


def parse_button(s: str) -> Button:
    s = s[1:-1]
    if len(s) == 1:
        return NumberButton(int(s))
    elif s[0] == '*':
        return MultButton(int(s[1:]))
    elif s[0] == '/':
        return DivButton(int(s[1:]))
    elif "->" in s:
        old, new = s.split("->")
        return ReplaceButton(int(old), int(new))
    elif s == "oct":
        return OctButton()
    elif s == "bksp":
        return BackspaceButton()
    else:
        raise ValueError(f"Unsupported button string: [{s}]")


def read_input(test: bool) -> list[Button]:
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        buttons_str = file.read().strip().split()
        buttons = [parse_button(s) for s in buttons_str]
    return buttons


def part1(test: bool = False):
    buttons = read_input(test=test)
    unique_outputs = {0}

    permutations = product(buttons, repeat=3)
    for permutation in permutations:
        display = 0
        for button in permutation:
            display = button.press(display)
        unique_outputs.add(display)

    print(sum(unique_outputs))


def part2(test: bool = False):
    buttons = read_input(test=test)
    unique_outputs = {0}
    inputs = {0}

    while True:
        new_outputs = set()
        for i in inputs:
            for button in buttons:
                output = button.press(i)
                if output in unique_outputs:
                    continue
                if output > 9999:
                    continue
                new_outputs.add(output)
    
        if len(new_outputs) == 0:
            break
        unique_outputs.update(new_outputs)
        inputs = new_outputs

    print(sum(unique_outputs))


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
