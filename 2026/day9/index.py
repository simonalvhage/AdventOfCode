import sys
from pathlib import Path
from ortools.sat.python import cp_model
from collections import defaultdict
HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod

base_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def part1(data) -> int | None:
    sum = 0
    changed = True
    while changed:
        changed = False
        for x, row in enumerate(data):
            for y, col in enumerate(range(len(data[0]))):
                if data[x][y] != ".":
                    continue
                if (x > 0 and data[x-1][y] in "|7F" and x < len(data)-1 and data[x+1][y] in "|LJ") or ((y == 0 or data[x][y-1] in "#|7J") and (y == len(data[0])-1 or data[x][y+1] in "#|FL")):
                    data[x][y] = "|"
                elif (y > 0 and data[x][y-1] in "-FL" and y < len(data[0])-1 and data[x][y+1] in "-7J") or ((x == 0 or data[x-1][y] in "#-LJ") and (x == len(data)-1 or data[x+1][y] in "#-7F")):
                    data[x][y] = "-"
                elif (x < len(data)-1 and data[x+1][y] in "|LJ" and y < len(data[0])-1 and data[x][y+1] in "-7J") or ((x == 0 or data[x-1][y] in "#-LJ") and (y == 0 or data[x][y-1] in "#|7J")):
                    data[x][y] = "F"
                elif (x < len(data)-1 and data[x+1][y] in "|LJ" and y > 0 and data[x][y-1] in "-FL") or ((x == 0 or data[x-1][y] in "#-LJ") and (y == len(data[0])-1 or data[x][y+1] in "#|FL")):
                    data[x][y] = "7"
                elif (x > 0 and data[x-1][y] in "|7F" and y < len(data[0])-1 and data[x][y+1] in "-7J") or ((x == len(data)-1 or data[x+1][y] in "#-7F") and (y == 0 or data[x][y-1] in "#|7J")):
                    data[x][y] = "L"
                elif (x > 0 and data[x-1][y] in "|7F" and y > 0 and data[x][y-1] in "-FL") or ((x == len(data)-1 or data[x+1][y] in "#-7F") and (y == len(data[0])-1 or data[x][y+1] in "#|FL")):
                    data[x][y] = "J"
                if data[x][y] != ".":
                    changed = True

    for x, row in enumerate(data):
        for y, col in enumerate(range(len(data[0]))):
            if data[x][y] in base_times:
                factor = 1 + x + 1000 * y
                time = base_times[data[x][y]] * factor
                sum += time

    return sum


def part2(data) -> int | None:
    model = cp_model.CpModel()
    nodes = {}
    #Give each node a value (len)
    for x, row in enumerate(data):
        for y, c in enumerate(row):
            if c != "#":
                nodes[(x, y)] = len(nodes)

    bridges = {}
    for x, y in nodes:
        if (x+1, y) in nodes and data[x][y] in ".|7F" and data[x+1][y] in ".|LJ":
            bridges[(x, y), (x+1, y)] = model.NewBoolVar("")
            bridges[(x+1, y), (x, y)] = model.NewBoolVar("")
        if (x, y+1) in nodes and data[x][y] in ".-FL" and data[x][y+1] in ".-7J":
            bridges[(x, y), (x, y+1)] = model.NewBoolVar("")
            bridges[(x, y+1), (x, y)] = model.NewBoolVar("")

    model.add_circuit([(nodes[a], nodes[b], v) for (a, b), v in bridges.items()])
    solver = cp_model.CpSolver()
    solver.solve(model)

    used = set()
    for (a, b), v in bridges.items():
        if solver.value(v):
            used.add((a, b))
            used.add((b, a))

    # U D L R -> directions
    shape = {"UD": "|", "LR": "-", "DR": "F", "DL": "7", "UR": "L", "UL": "J"}
    for x, y in nodes:
        s = ""
        if ((x, y), (x-1, y)) in used: s += "U"
        if ((x, y), (x+1, y)) in used: s += "D"
        if ((x, y), (x, y-1)) in used: s += "L"
        if ((x, y), (x, y+1)) in used: s += "R"
        data[x][y] = shape[s]

    return part1(data)


if __name__ == "__main__":
    reader = InputReader(HERE / "input.txt")
    # data = reader.lines()              # List of strings (default)
    # data = reader.integers()           # List of integers
    # data = reader.int_lines()          # All ints per line, e.g. [[1, 2, 3], ...]
    # data = reader.int_grid()           # 2D grid of single-digit ints
    data = reader.char_grid()          # 2D grid of characters
    # data = reader.blocks()             # Groups separated by blank lines
    # data = reader.comma_separated_ints()  # Comma-separated integers
    # data = reader.lines()

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
