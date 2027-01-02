import re
from itertools import product
from functools import reduce


class Button:
    NUM = object()
    MUL = object()
    DIV = object()
    SWAP = object()
    OCT = object()
    BKSP = object()

    NUM_RE = re.compile(r"[0-9]")
    MUL_RE = re.compile(r"\*[0-9]")
    DIV_RE = re.compile(r"\/[0-9]")
    SWAP_RE = re.compile(r"[0-9]->[0-9]")
    OCT_RE = re.compile(r"oct")
    BKSP_RE = re.compile(r"bksp")

    def __init__(self, format: str) -> None:
        self.symbol = format.strip("[]")
        self.kind = None
        self.value = None
        if Button.NUM_RE.fullmatch(self.symbol):
            self.kind = Button.NUM
            self.value = int(self.symbol)
        elif Button.MUL_RE.fullmatch(self.symbol):
            self.kind = Button.MUL
            self.value = int(self.symbol.strip("*"))
        elif Button.DIV_RE.fullmatch(self.symbol):
            self.kind = Button.DIV
            self.value = int(self.symbol.strip("/"))
        elif Button.SWAP_RE.fullmatch(self.symbol):
            self.kind = Button.SWAP
            self.value = (self.symbol[0], self.symbol[-1])
        elif Button.OCT_RE.fullmatch(self.symbol):
            self.kind = Button.OCT
            self.value = None
        elif Button.BKSP_RE.fullmatch(self.symbol):
            self.kind = Button.BKSP
            self.value = None
        else:
            raise ValueError(self.symbol)

    def apply(self, x: int) -> int:
        match self.kind:
            case Button.NUM:
                return 10 * x + self.value
            case Button.MUL:
                return x * self.value
            case Button.DIV:
                return x // self.value
            case Button.SWAP:
                swap_from, swap_to = self.value
                res = "".join([swap_to if d == swap_from else d for d in str(x)])
                return int(res)
            case Button.OCT:
                return int(oct(x)[2:])
            case Button.BKSP:
                return 0 if x < 10 else int(str(x)[:-1])
            case _:
                raise ValueError(self.symbol)


def dfs(start, button_list, max_value=10_000):
    visited = set()
    stack = [start]

    while stack:
        value = stack.pop()
        if value in visited:
            continue

        visited.add(value)

        neighbors = [b.apply(value) for b in button_list]
        for neighbor in neighbors:
            if neighbor not in visited and neighbor < max_value:
                stack.append(neighbor)

    return visited


def solve_part_one(file):
    with open(file) as f:
        input_string = f.readline()
    input_symbols = input_string.strip().split()
    input_buttons = [Button(s) for s in input_symbols]

    reachable = set([0])
    starting_value = 0
    current_number = starting_value

    for sequence_length in [1, 2, 3]:
        button_sequences = product(input_buttons, repeat=sequence_length)
        for seqeunce in button_sequences:
            result = reduce(lambda x, b: b.apply(x), seqeunce, starting_value)
            reachable.add(result)

    print(f"Sum of reachable numbers: {sum(list(reachable))}")


def solve_part_two(file):
    with open(file) as f:
        input_string = f.readline()
    input_symbols = input_string.strip().split()
    input_buttons = [Button(s) for s in input_symbols]

    starting_value = 0
    max_value = 10_000  # max 4 digits
    reachable = dfs(starting_value, input_buttons, max_value=max_value)

    print(f"Sum of reachable numbers: {sum(list(reachable))}")


if __name__ == "__main__":
    file = "day5.txt"
    solve_part_one(file)
    solve_part_two(file)
