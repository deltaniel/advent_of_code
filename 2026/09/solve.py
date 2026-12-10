from pathlib import Path
import numpy as np

script_dir = Path(__file__).resolve().parent

mappings = {    # for Mainboard.update_trace: trace: ((block1, block2), (connected1, connected2), print_time)
    '|': ((1, 3), (0, 2), 2),
    '-': ((0, 2), (1, 3), 3),
    'F': ((0, 3), (1, 2), 5),
    '7': ((0, 1), (2, 3), 7),
    'L': ((2, 3), (0, 1), 11),
    'J': ((1, 2), (0, 3), 13),
}


class Mainboard:
    def __init__(self, board: np.ndarray):
        self.board = board

    def update_trace(self, x: int, y: int) -> bool:
        if self.board[x, y] != '.':
            return False

        blocked = [False, False, False, False]  # [top, right, bottom, left]
        connected = [False, False, False, False]
        # top
        blocked[0] = x == 0 or self.board[x-1, y] in ('#', '-', 'L', 'J')
        connected[0] = not blocked[0] and self.board[x-1, y] != '.'
        # right
        blocked[1] = y == self.board.shape[1] - 1 or self.board[x, y+1] in ('#', '|', 'F', 'L')
        connected[1] = not blocked[1] and self.board[x, y+1] != '.'
        # bottom
        blocked[2] = x == self.board.shape[0] - 1 or self.board[x+1, y] in ('#', '-', 'F', '7')
        connected[2] = not blocked[2] and self.board[x+1, y] != '.'
        # left
        blocked[3] = y == 0 or self.board[x, y-1] in ('#', '|', '7', 'J')
        connected[3] = not blocked[3] and self.board[x, y-1] != '.'

        if sum(blocked) != 2 and sum(connected) != 2:
            return False

        for trace, ((b1, b2), (c1, c2), _) in mappings.items():
            if (blocked[b1] and blocked[b2]) or (connected[c1] and connected[c2]):
                self.board[x, y] = trace
                break

        return True

    def update_board(self) -> None:
        while True:
            update_count = 0
            for x in range(self.board.shape[0]):
                for y in range(self.board.shape[1]):
                    update_count += self.update_trace(x, y)
            if update_count == 0:
                return

    def calculate_time(self) -> int:
        def f(row, col):
            return 1 + row + col * 1000
        factor = np.fromfunction(f, self.board.shape, dtype=int)

        trace_costs = np.zeros_like(self.board, dtype=int)
        for trace, (_, _, print_time) in mappings.items():
            trace_costs[self.board == trace] = print_time

        return int(np.sum(np.multiply(trace_costs, factor)))


def read_input(test: bool):
    board = []
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            board.append(list(line.strip()))
    return Mainboard(np.array(board))


def part1(test: bool = False):
    board = read_input(test=test)
    board.update_board()
    print(board.calculate_time())


def part2(test: bool = False):
    x = read_input(test=test)


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    # print("Part 2:")
    # part2(test=test)
