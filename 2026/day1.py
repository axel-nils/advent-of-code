from collections import defaultdict
from functools import reduce


def solve_part_one(file):
    id_occurances = defaultdict(int)
    with open(file) as f:
        full_list = f.readlines()
    for line in full_list:
        id_occurances[int(line.strip())] += 1

    most_common = sorted(id_occurances, key=id_occurances.get, reverse=True)[0:3]
    product = reduce(lambda a, b: a * b, most_common, 1)
    print(f"Product of most common IDs: {product}")


def solve_part_two(file):
    id_occurances = defaultdict(int)
    with open(file) as f:
        full_list = f.readlines()
    for line in full_list:
        id_occurances[int(line.strip())] += 1

    least_common = sorted(id_occurances, key=id_occurances.get, reverse=False)[0:3]
    product = reduce(lambda a, b: a * b, least_common, 1)
    print(f"Product of least common IDs: {product}")


if __name__ == "__main__":
    file = "day1.txt"
    solve_part_one(file)
    solve_part_two(file)
