from __future__ import annotations

from pathlib import Path

script_dir = Path(__file__).resolve().parent


class Instruction:
    def __init__(self, s: str):
        self.s = s

    def resolve(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        if "is at" in self.s:
            coord = self.s.split("is at ")[1]
            return tuple(map(int, coord.split(',')))
        elif "from" in self.s:
            clause = self.s.split("is ")[1]
            dist_str, origin_label = clause.split(' from ')
            origin = instructions[origin_label].resolve(instructions)
            dx, dy = tuple(map(int, dist_str.split(',')))
            return (origin[0] + dx, origin[1] + dy)
        elif "between" in self.s:
            clause = self.s.split("between ")[1]
            label_a, label_b = clause.split(" and ")
            coord_a = instructions[label_a].resolve(instructions)
            coord_b = instructions[label_b].resolve(instructions)
            return (((coord_a[0] + coord_b[0]) // 2), ((coord_a[1] + coord_b[1]) // 2))
        else:
            raise ValueError(f"Unsupported instruction: {self.s}")


def read_input(test: bool) -> dict[str, Instruction]:
    instructions = dict()
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            label, s = line.strip().split(None, maxsplit=1)
            instructions[label] = Instruction(s)
    return instructions


def part1(test: bool = False):
    instructions = read_input(test=test)
    coord = instructions["SHOVEL"].resolve(instructions)
    print(coord)


def part2(test: bool = False):
    if test:
        print("Testing not valid for this part")
        return
    pass


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
