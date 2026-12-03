import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod

def check_if_square(data, posx, posy):
    count = 0
    for k in range(1, len(data) - max(posx, posy)):
        if data[posy][posx + k] == "#" and data[posy + k][posx] == "#" and data[posy + k][posx + k] == "#":
            count += 1
    return count

def check_if_rotated_square(data, posx, posy):
    count = 0
    for dx in range(1, len(data)):
        for dy in range(0, len(data)):
            #corner 2(pos x and y): go dx to right and dy down
            x2 = posx + dx
            y2 = posy + dy
            #corner 3: same but rotated 90 degrees(down left from corner 1)
            x3 = posx - dy
            y3 = posy + dx
            #corner 4: from corner 2 but down left
            x4 = x2 - dy
            y4 = y2 + dx
            if x3 < 0 or x2 >= len(data) or y4 >= len(data):
                break
            if data[y2][x2] == "#" and data[y3][x3] == "#" and data[y4][x4] == "#":
                count += 1
    return count


def part1(data) -> int | None:
    count = 0
    for y, line in enumerate(data):
        for x, upper_left in enumerate(line):
            if upper_left == "#":
                count += check_if_square(data, x, y)
    return count


def part2(data) -> int | None:
    count = 0
    for y, line in enumerate(data):
        for x, upper_left in enumerate(line):
            if upper_left == "#":
                count += check_if_rotated_square(data, x, y)
    return count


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
