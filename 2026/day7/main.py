import sys
from pathlib import Path
import z3
HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod


def part1(data) -> str | None:
    result = None
    positions = {}
    while "SHOVEL" not in positions:
        for line in data:
            location, instruction = line.split("is ")
            location = location.strip()
            if "between" in instruction:
                instruction = instruction.replace("between", "")
                start, end = instruction.split(" and ")
                start, end = start.strip(), end.strip()
                if start in positions and end in positions:
                    positions[location] = ((positions[start][0] + positions[end][0]) // 2,
                                           (positions[start][1] + positions[end][1]) // 2)
            elif "from" in instruction:
                instruction = instruction.replace("from", "")
                coords, reference = instruction.split()
                start, end = coords.split(",")
                if reference in positions:
                    positions[location] = (int(start) + positions[reference][0],
                                           int(end) + positions[reference][1])
            elif "at" in instruction:
                instruction = instruction.replace("at", "")
                start, end = instruction.strip().split(",")
                positions[location] = (int(start), int(end))
    result = f"{positions['SHOVEL'][0]},{positions['SHOVEL'][1]}"
    return result

def part2(data) -> str | None:
    result = None
    solver = z3.Solver()
    for line in data:
        location, instruction = line.split("is ")
        location = location.strip()
        if "between" in instruction:
            instruction = instruction.replace("between", "")
            start, end = instruction.split(" and ")
            start, end = start.strip(), end.strip()
            solver.add(2 * z3.Real(location + "x") == z3.Real(start + "x") + z3.Real(end + "x"),
                       2 * z3.Real(location + "y") == z3.Real(start + "y") + z3.Real(end + "y"))
        elif "from" in instruction:
            instruction = instruction.replace("from", "")
            coords, reference = instruction.split()
            start, end = coords.split(",")
            solver.add(z3.Real(location + "x") == z3.Real(reference + "x") + int(start),
                       z3.Real(location + "y") == z3.Real(reference + "y") + int(end))
        elif "at" in instruction:
            instruction = instruction.replace("at", "")
            start, end = instruction.strip().split(",")
            solver.add(z3.Real(location + "x") == int(start),
                       z3.Real(location + "y") == int(end))
    solver.check()
    model = solver.model()
    result = f"{model[z3.Real('Xx')]},{model[z3.Real('Xy')]}"
    return result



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
