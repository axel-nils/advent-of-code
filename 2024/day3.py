import numpy as np
import re


def read(file_path):
    with open(file_path, "r") as file:
        data = file.read().replace("\n", "")
    return data


def part_one(file_path):
    program = read(file_path)

    mul_pattern = r"mul\((?P<X>\d+),(?P<Y>\d+)\)"
    instructions = re.finditer(mul_pattern, program)

    products = map(lambda i: int(i.group("X")) * int(i.group("Y")), instructions)
    total = np.sum(list(products))
    print(f"The sum resulting from the valid instructions is: {total}")


def part_two(file_path):
    program = read(file_path)

    do_mul_pattern = r"mul\((?P<X>\d+),(?P<Y>\d+)\)|do\(\)|don't\(\)"
    instructions = re.finditer(do_mul_pattern, program)

    do = True
    total = 0
    for i in instructions:
        match i.group(0):
            case "do()":
                do = True
            case "don't()":
                do = False
            case _:
                if do:
                    total += int(i.group("X")) * int(i.group("Y"))

    print(f"The sum when also considering do() or don't() is: {total}")


if __name__ == "__main__":
    file = "day3.txt"
    part_one(file)
    part_two(file)
