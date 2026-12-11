from pathlib import Path
from functools import partial

script_dir = Path(__file__).resolve().parent


def lt(a: int, b: int) -> bool:
    return a < b

def gt(a: int, b: int) -> bool:
    return a > b


class Instruction:
    def __init__(self, operation: str, value: int, conditional: partial|None = None):
        self.operation = operation
        self.value = value
        self.conditional = conditional

    def eval(self, x):
        if self.conditional is not None and not self.conditional(x):
            return x

        if self.operation == "+":
            return x + self.value
        else:
            return self.value - x


    @classmethod
    def from_str(cls, s: str):
        s = s.strip().split()
        operation = s[3]
        if operation == "+":
            value = int(s[4])
        else:
            value = int(s[2])

        conditional = None
        if len(s) > 8:
            if s[7] == '>':
                conditional = partial(gt, b=int(s[8]))
            else:
                conditional = partial(lt, b=int(s[8]))

        return cls(operation, value, conditional)


def read_input(test: bool) -> list[Instruction]:
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        instructions = [Instruction.from_str(line) for line in file]
    return instructions


def part1(test: bool = False):
    instructions = read_input(test=test)
    acc = 2026
    for instruction in instructions:
        acc = instruction.eval(acc)

    print(acc)


def part2(test: bool = False):
    x = read_input(test=test)


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
