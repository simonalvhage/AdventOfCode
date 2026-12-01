import re
from collections.abc import Hashable, Iterator, Sequence
from math import prod  # noqa: F401  (re-export: prod([2, 3, 4]) -> 24)
from pathlib import Path

DIRS4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DIRS8 = DIRS4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def ints(s: str) -> list[int]:
    """All integers in a string, including negatives. ints('p=3,-4 v=1') -> [3, -4, 1]"""
    return [int(x) for x in re.findall(r"-?\d+", s)]


def in_bounds(grid: Sequence[Sequence], r: int, c: int) -> bool:
    """True if (r, c) is inside the grid."""
    return 0 <= r < len(grid) and 0 <= c < len(grid[r])


def neighbors(grid: Sequence[Sequence], r: int, c: int, dirs=DIRS4) -> Iterator[tuple[int, int]]:
    """Yield in-bounds neighbor coordinates. Use dirs=DIRS8 to include diagonals."""
    for dr, dc in dirs:
        nr, nc = r + dr, c + dc
        if in_bounds(grid, nr, nc):
            yield nr, nc


def find(grid: Sequence[Sequence], ch) -> tuple[int, int]:
    """Coordinates of the first cell equal to ch."""
    return next((r, c) for r, row in enumerate(grid) for c, v in enumerate(row) if v == ch)


def find_all(grid: Sequence[Sequence], ch) -> list[tuple[int, int]]:
    """Coordinates of every cell equal to ch."""
    return [(r, c) for r, row in enumerate(grid) for c, v in enumerate(row) if v == ch]


class DSU:
    """Union-find (disjoint set union) for grouping/connected components."""

    def __init__(self):
        self.parent: dict[Hashable, Hashable] = {}
        self.size: dict[Hashable, int] = {}

    def find(self, x: Hashable) -> Hashable:
        if x not in self.parent:
            self.parent[x] = x
            self.size[x] = 1
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: Hashable, b: Hashable) -> bool:
        """Merge the groups of a and b. Returns False if they were already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True

    def groups(self) -> int:
        """Number of separate groups."""
        return sum(1 for x in self.parent if self.parent[x] == x)

    def group_sizes(self) -> list[int]:
        """Sizes of all groups, largest first."""
        return sorted((self.size[x] for x in self.parent if self.parent[x] == x), reverse=True)


class InputReader:
    """Fast input reader with multiple parsing modes for Advent of Code."""

    def __init__(self, file_path: str = "input.txt"):
        self.file_path = Path(file_path)
        self._raw_content = None

    @property
    def raw(self) -> str:
        """Get raw file content (cached)."""
        if self._raw_content is None:
            self._raw_content = self.file_path.read_text().replace("\r\n", "\n")
        return self._raw_content

    def lines(self, strip: bool = True) -> list[str]:
        """Get lines as list of strings."""
        content = self.raw.strip() if strip else self.raw
        return content.splitlines()

    def integers(self) -> list[int]:
        """Parse all integers in the file (one per line)."""
        return [int(line) for line in self.lines() if line]

    def int_grid(self) -> list[list[int]]:
        """Parse as grid of single-digit integers."""
        return [[int(c) for c in line] for line in self.lines()]

    def char_grid(self) -> list[list[str]]:
        """Parse as grid of characters."""
        return [list(line) for line in self.lines()]

    def blocks(self) -> list[list[str]]:
        """Split input into blocks separated by blank lines."""
        return [block.splitlines() for block in self.raw.strip().split("\n\n")]

    def comma_separated_ints(self) -> list[int]:
        """Parse comma-separated integers."""
        return [int(x) for x in self.raw.strip().split(",")]

    def int_lines(self) -> list[list[int]]:
        """All integers on each line, e.g. '1,2,3' -> [1, 2, 3]."""
        return [ints(line) for line in self.lines()]
