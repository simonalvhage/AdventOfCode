import sys
from pathlib import Path
from math import isqrt
HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod


def part1(data) -> int | None:
    seed = data[0].split(" ")[1]
    new_long_seed = seed
    numbers_to_move = 1
    password_start = int(data[1].split("start: ")[1])
    password_length = int(data[2].split("length: ")[1])
    for char in range(0, password_start + password_length):
        new_long_seed += new_long_seed[char:char + numbers_to_move][::-1]
        numbers_to_move += 1
        if len(new_long_seed) >= password_start - 1 + password_length:
            break
    new_seed = new_long_seed[password_start - 1:password_start - 1 + password_length]
    return new_seed


def part2(data) -> str | None:
    seed = data[0].split(" ")[1]
    new_long_seed = seed
    numbers_to_move = 1
    password_start = int(data[1].split("start: ")[1]) + 100000000000000
    password_length = int(data[2].split("length: ")[1])
    keep_length = 28300000 # string length ish = N²/2, so reaching 10^14 takes ish N = √(2·10^14) = 14.1M steps. Step N only reads up to char ish 2N, so we never read past 28.3M chars.
    total_length = len(seed)
    new_seed = ""
    for char in range(0, password_start + password_length):
        if len(new_long_seed) < keep_length:
            new_long_seed += new_long_seed[char:char + numbers_to_move][::-1]
        for pos in range(max(total_length, password_start - 1),
                         min(total_length + numbers_to_move, password_start - 1 + password_length)):
            new_seed += new_long_seed[char + numbers_to_move - 1 - (pos - total_length)]
        total_length += numbers_to_move
        numbers_to_move += 1
        if total_length >= password_start - 1 + password_length:
            break
    return new_seed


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
