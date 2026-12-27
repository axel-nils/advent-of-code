from itertools import product


def is_valid_square(tree_map, corners):
    for j, i in corners:
        if i < 0 or i >= len(tree_map[0]) or j < 0 or j >= len(tree_map):
            return False
        c = tree_map[j][i]
        if c != "#":
            return False
    return True


def get_rotated_corners(y_0, x_0, rotation, side_length):
    corners = [
        (y_0, x_0),  # top left
        (y_0 + rotation, x_0 + side_length - rotation),  # top right
        (y_0 + side_length, x_0 + side_length - 2 * rotation),  # bottom right
        (y_0 + side_length - rotation, x_0 - rotation),  # bottom left
    ]
    return corners


def solve_part_one(file):
    with open(file) as f:
        full_input = f.readlines()
    tree_map = [row.strip() for row in full_input]

    num_rows = len(tree_map)
    num_cols = len(tree_map[0])
    squares = set()

    for y_0, x_0 in product(range(num_cols), range(num_rows)):
        if tree_map[y_0][x_0] == "#":
            for side_length in range(1, min(num_rows - y_0, num_cols - x_0)):
                corners = product((y_0, y_0 + side_length), (x_0, x_0 + side_length))
                if is_valid_square(tree_map, corners):
                    squares.add(((y_0, x_0), side_length))
    print(f"Number of squares: {len(squares)}")


def solve_part_two(file):
    with open(file) as f:
        full_input = f.readlines()
    tree_map = [row.strip() for row in full_input]

    num_rows = len(tree_map)
    num_cols = len(tree_map[0])
    squares = set()

    for y_0, x_0 in product(range(num_cols), range(num_rows)):
        if tree_map[y_0][x_0] == "#":
            for rotation in range(x_0 + 1):
                for side_length in range(
                    1, min(num_rows - x_0 + rotation, num_cols - y_0)
                ):
                    corners = get_rotated_corners(y_0, x_0, rotation, side_length)
                    if is_valid_square(tree_map, corners):
                        squares.add((sorted(corners)[0], sorted(corners)[-1]))
    print(f"Number of potentially rotated squares: {len(squares)}")


if __name__ == "__main__":
    file = "day3.txt"
    solve_part_one(file)
    solve_part_two(file)
