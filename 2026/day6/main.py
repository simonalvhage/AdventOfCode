import sys
from pathlib import Path
import networkx as nx
import numpy as np

HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod


def part1(data) -> int | None:
    grid = nx.Graph()
    for line in data:
        first_bulb, connected_bulbs = line.split("-")
        grid.add_edges_from((int(first_bulb), int(b)) for b in connected_bulbs.split(","))
    return nx.center(grid)[0]

def part2(data) -> int | None:
    grid = nx.Graph()
    for line in data:
        first_bulb, connected_bulbs = line.split("-")
        grid.add_edges_from((int(first_bulb), int(b)) for b in connected_bulbs.split(","))

    n = int(len(grid) ** 0.5)
    pos = nx.vf2pp_isomorphism(grid, nx.grid_2d_graph(n, n))

    # Calculate rotation from known positions.
    known_positions = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    rows = [[*pos[bulb], 1] for bulb in known_positions]
    rule = np.linalg.solve(rows, list(known_positions.values()))

    # Use same rotation for lamp 26
    x, y = np.array([*pos[2026], 1]) @ rule
    return x,y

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
