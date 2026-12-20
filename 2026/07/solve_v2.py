from __future__ import annotations

from pathlib import Path
import sympy as sp

script_dir = Path(__file__).resolve().parent


def make_point(name):
    return sp.Matrix(sp.symbols(f'{name}_x {name}_y'))


def parse_instruction(s: str) -> list[sp.Expr]:
    s = s.strip().split()
    if "at" in s:
        label = make_point(s[0])
        pt = sp.Matrix(tuple(map(int, s[3].split(','))))
        return list(label - pt)
    if "from" in s:
        a = make_point(s[0])
        b = make_point(s[4])
        dist = sp.Matrix(tuple(map(int, s[2].split(','))))
        return list(a - b - dist)
    if "between" in s:
        a = make_point(s[3])
        b = make_point(s[0])
        c = make_point(s[5])
        return list(b - (a + c) / 2)
    raise ValueError("Invalid instruction!", s)


def read_input(test: bool) -> list[sp.Expr]:
    instructions = []
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            instructions.extend(parse_instruction(line))
    return instructions


def part1(test: bool = False):
    instructions = read_input(test=test)
    SHOVEL = make_point("SHOVEL")
    solution = sp.solve(instructions, dict=True)[0]
    coord = SHOVEL.subs(solution)
    print(f"{coord[0]},{coord[1]}")


def part2(test: bool = False):
    if test:
        print("Testing not valid for this part")
        return
    instructions = read_input(test=test)
    X = make_point("X")
    solution = sp.solve(instructions, dict=True)[0]
    coord = X.subs(solution)
    print(f"{coord[0]},{coord[1]}")


if __name__ == "__main__":
    test = False

    # TODO: super slow, implement more efficient algorithm

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
