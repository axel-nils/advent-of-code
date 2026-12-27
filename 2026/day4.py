from itertools import product
from collections import defaultdict


def length_works(barcode, color_positions, length):
    candidate_sequences = [
        sequence
        for sequence in product(color_positions, repeat=length)
        if all(color in sequence for color in color_positions)
    ]
    for instruction_sequence in candidate_sequences:
        position_matches = [
            instruction_sequence[i % length] == color
            for (i, color) in enumerate(barcode)
            if color != "?"
        ]
        if all(position_matches):
            return True, instruction_sequence
    return False, None


def solve_part_one(file):
    with open(file) as f:
        full_input = f.readlines()

    barcodes = [row.strip() for row in full_input]
    instruction_count_by_barcode = defaultdict(int)

    for barcode in barcodes:
        if all(color == "?" for color in barcode):
            instruction_count_by_barcode[barcode] += 1
            continue
        color_positions = set()
        for i, color in enumerate(barcode):
            if color == "?":
                continue
            color_positions.add(color)
        for length in range(len(color_positions), len(barcode) + 1):
            found, instruction_sequence = length_works(barcode, color_positions, length)
            if found:
                instruction_count_by_barcode[barcode] += len(instruction_sequence)
                break
        else:
            raise RuntimeError(f"No sequence found for {barcode}")

    print(f"Minimum number of instructions: {sum(instruction_count_by_barcode.values())}")


def solve_part_two(file):
    with open(file) as f:
        full_input = f.readlines()

    barcode = "".join([row.strip() for row in full_input])
    if all(color == "?" for color in barcode):
        min_instructions = 1
    else:
        color_positions = defaultdict(list)

        for i, color in enumerate(barcode):
            if color != "?":
                color_positions[color].append(i)
        for length in range(len(color_positions), len(barcode) + 1):
            residue_classes = dict()
            for residue in range(length):
                residue_classes[residue] = barcode[residue::length]
            for residue, values in residue_classes.items():
                known_colors_in_class = set(values)
                if "?" in known_colors_in_class:
                    known_colors_in_class.remove("?")
                residue_classes[residue] = known_colors_in_class
            if max([len(values) for values in residue_classes.values()]) <= 1:
                min_instructions = length
                break
        else:
            raise RuntimeError(f"No sequence found for {barcode}")

    print(f"Minimum number of instructions: {min_instructions}")


if __name__ == "__main__":
    file = "day4.txt"
    solve_part_one(file)
    solve_part_two(file)
