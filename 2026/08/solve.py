from pathlib import Path
from dataclasses import dataclass

script_dir = Path(__file__).resolve().parent


@dataclass
class Parameters:
    seed: str
    start: int
    length: int

    def expand(self) -> str:
        s = self.seed
        n = 1
        while len(s) < self.start + self.length:
            sub = s[n-1:2*n-1]
            s += sub[::-1]
            n += 1
        return s

    def query(self, i: int) -> str:
        if i < len(self.seed):
            return self.seed[i]
        i -= len(self.seed)

        n = 1
        while i >= n:
            i -= n
            n += 1

        ref = 2*n - 2 - i
        return self.query(ref)
        

def read_input(test: bool):
    vals = []
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            vals.append(line.strip().split()[-1])
    vals[1] = int(vals[1])
    vals[2] = int(vals[2])
    return Parameters(*vals)


def part1(test: bool = False):
    p = read_input(test=test)
    expanded = p.expand()
    password = expanded[p.start - 1:p.start + p.length - 1]
    print(password)


def part2(test: bool = False):
    p = read_input(test=test)
    p.start += 100000000000000

    s = [p.query(i) for i in range(p.start-1, p.start + p.length - 1)]
    password = "".join(s)
    print(password)


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
