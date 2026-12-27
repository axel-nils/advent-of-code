from collections import defaultdict
from functools import reduce

ORDER = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
NUM_COLORS = 6


def distance(c_1, c_2):
    d = (ORDER[c_2] - ORDER[c_1]) % NUM_COLORS
    if d == 0:
        return NUM_COLORS
    return d


def solve_part_one(file):
    with open(file) as f:
        program = f.readline().strip()

    first = ORDER[program[0]]
    travel = 6 if first == 0 else first
    travel += sum([distance(c, program[i + 1]) for i, c in enumerate(program[:-1])])
    print(f"Distance traveled: {travel}")


def solve_part_two(file):
    with open(file) as f:
        program = f.readline().strip()
    program = sorted(program, key=lambda c: 6 if c == "r" else ORDER[c], reverse=True)

    first = ORDER[program[0]]
    travel = 6 if first == 0 else first
    travel += sum([distance(c, program[i + 1]) for i, c in enumerate(program[:-1])])
    print(f"Maximal distance: {travel}")


if __name__ == "__main__":
    file = "day2.txt"
    solve_part_one(file)
    solve_part_two(file)
