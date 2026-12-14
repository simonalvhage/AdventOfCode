import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod
import networkx as nx
from scipy.optimize import linear_sum_assignment


def part1(data) -> int | None:
    result = 1
    for block in data:
        graph = nx.Graph()
        robots = []
        shelters = []
        for x, row in enumerate(block):
            for y, col in enumerate(row):
                if col == "#":
                    continue
                if col == "@":
                    robots.append((x, y))
                elif col == "S":
                    shelters.append((x, y))
                if block[x + 1][y] != "#":
                    graph.add_edge((x, y), (x + 1, y))
                if block[x][y + 1] != "#":
                    graph.add_edge((x, y), (x, y + 1))
                if block[x - 1][y] != "#":
                    graph.add_edge((x, y), (x - 1, y))
                if block[x][y - 1] != "#":
                    graph.add_edge((x, y), (x, y - 1))

        all_journeys = []
        for robot in robots:
            distances = nx.single_source_shortest_path_length(graph, robot)
            row = []
            for shelter in shelters:
                row.append(distances.get(shelter, 99999999))
            all_journeys.append(row)

        robot_id, shelter_id = linear_sum_assignment(all_journeys)
        least_steps = 0
        for x in range(len(robot_id)):
            least_steps += all_journeys[robot_id[x]][shelter_id[x]]

        result *= least_steps
    return result

def all_robots_in_shelter(level, shelters):
    for state in level:
        if all(r in shelters for r in state):
            return True
    return False

def part2(data) -> int | None:
    result = 1
    for block in data:
        graph = nx.Graph()
        robots = []
        shelters = []
        for x, row in enumerate(block):
            for y, col in enumerate(row):
                if col == "#":
                    continue
                if col == "@":
                    robots.append((x, y))
                elif col == "S":
                    shelters.append((x, y))
                if block[x + 1][y] != "#":
                    graph.add_edge((x, y), (x + 1, y))
                if block[x][y + 1] != "#":
                    graph.add_edge((x, y), (x, y + 1))
                if block[x - 1][y] != "#":
                    graph.add_edge((x, y), (x - 1, y))
                if block[x][y - 1] != "#":
                    graph.add_edge((x, y), (x, y - 1))

        to_shelter = nx.multi_source_dijkstra_path_length(graph, shelters)

        level = [tuple(robots)]
        seen = set(level)
        least_steps = 0
        while not all_robots_in_shelter(level, shelters):
            next_level = []
            for robots in level:
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    moved = []
                    for x, y in robots:
                        if graph.has_edge((x, y), (x + dx, y + dy)):
                            moved.append((x + dx, y + dy))
                        else:
                            moved.append((x, y))
                    moved = tuple(moved)
                    if moved not in seen:
                        seen.add(moved)
                        distance = 0
                        for robot in moved:
                            distance += to_shelter[robot]
                        next_level.append((distance, moved))

            # only keep the 5000 best, because i dont have 100TB of ram :(
            next_level.sort()
            level = []
            for distance, robots in next_level[:5000]:
                level.append(robots)
            least_steps += 1
        result *= least_steps
    return result


if __name__ == "__main__":
    reader = InputReader(HERE / "input.txt")
    # data = reader.lines()              # List of strings (default)
    # data = reader.integers()           # List of integers
    # data = reader.int_lines()          # All ints per line, e.g. [[1, 2, 3], ...]
    # data = reader.int_grid()           # 2D grid of single-digit ints
    #data = reader.char_grid()          # 2D grid of characters
    data = reader.blocks()             # Groups separated by blank lines
    # data = reader.comma_separated_ints()  # Comma-separated integers
    #data = reader.lines()

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
