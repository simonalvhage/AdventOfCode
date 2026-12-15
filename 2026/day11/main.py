import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod


def part1(data, acc=2026) -> int | None:
    for line in data:
        line = line.split("acc = ")[1].replace(" ", "")
        if "if" in line:
            instruction, expression = line.split("if")
            if "<" in expression:
                first, second = expression.split("<")
                if first == "acc":
                    if acc < int(second):
                        if "+" in instruction:
                            first_digit, second_digit = instruction.split("+")
                            if first_digit == "acc":
                                acc = acc + int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) + acc
                        if "-" in instruction:
                            first_digit, second_digit = instruction.rsplit("-", 1)
                            if first_digit == "acc":
                                acc = acc - int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) - acc
                if second == "acc":
                    if int(first) < acc :
                        if "+" in instruction:
                            first_digit, second_digit = instruction.split("+")
                            if first_digit == "acc":
                                acc = acc + int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) + acc
                        if "-" in instruction:
                            first_digit, second_digit = instruction.split("-")
                            if first_digit == "acc":
                                acc = acc - int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) - acc
            elif ">" in expression:
                first, second = expression.split(">")
                if first == "acc":
                    if acc > int(second):
                        if "+" in instruction:
                            first_digit, second_digit = instruction.split("+")
                            if first_digit == "acc":
                                acc = acc + int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) + acc
                        if "-" in instruction:
                            first_digit, second_digit = instruction.rsplit("-", 1)
                            if first_digit == "acc":
                                acc = acc - int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) - acc
                if second == "acc":
                    if int(first) > acc:
                        if "+" in instruction:
                            first_digit, second_digit = instruction.split("+")
                            if first_digit == "acc":
                                acc = acc + int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) + acc
                        if "-" in instruction:
                            first_digit, second_digit = instruction.rsplit("-", 1)
                            if first_digit == "acc":
                                acc = acc - int(second_digit)
                            elif second_digit == "acc":
                                acc = int(first_digit) - acc
        else:
            if "+" in line:
                first_digit, second_digit = line.split("+")
                acc = acc + int(second_digit)
            elif "-" in line:
                first_digit, second_digit = line.rsplit("-", 1)
                acc = int(first_digit) - acc

    return acc

def part2(data) -> int:
    target = 2026
    #big elite number range
    intervals = {(-10**1337, 10**1337): 1}

    for line in data:
        new_intervals = {}

        for (low, high), count in intervals.items():
            parts = []
            if "if" in line:
                instruction, expression = line.split("if")
                if "<" in expression:
                    first, second = expression.split("<")
                    limit = int(second) - 1
                elif ">" in expression:
                    first, second = expression.split(">")
                    limit = int(second)

                if low <= limit:
                    parts.append((low, min(high, limit)))
                if high > limit:
                    parts.append((max(low, limit + 1), high))
            else:
                parts.append((low, high))

            for part_low, part_high in parts:
                start = part1([line], part_low)
                end = part1([line], part_high)
                if start > end:
                    start, end = end, start #"X - acc" flips the order

                old_count = new_intervals.get((start, end), 0)
                new_intervals[(start, end)] = old_count + count

        intervals = new_intervals

    total = 0
    for (low, high), count in intervals.items():
        if low <= target <= high:
            total = total + count
    return total

if __name__ == "__main__":
    reader = InputReader(HERE / "input.txt")
    # data = reader.lines()              # List of strings (default)
    # data = reader.integers()           # List of integers
    # data = reader.int_lines()          # All ints per line, e.g. [[1, 2, 3], ...]
    # data = reader.int_grid()           # 2D grid of single-digit ints
    # data = reader.char_grid()          # 2D grid of characters
    # data = reader.blocks()             # Groups separated by blank lines
    # data = reader.comma_separated_ints()  # Comma-separated integers
    data = reader.lines()

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
