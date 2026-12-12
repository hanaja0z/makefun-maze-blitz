import os
import sys

# '#' -> '0', every other byte -> '1', so a maze row becomes a binary string
# that int(..., 2) turns into a bitmask in C speed.
_TABLE = bytes(48 if i == 35 else 49 for i in range(256))
_MASKS = {}


def _masks(rows, cols):
    # Edge-column masks from a geometric series: one bit every `cols` bits,
    # built with two big-integer ops instead of a Python loop over rows.
    key = (rows, cols)
    got = _MASKS.get(key)
    if got is None:
        col_first = ((1 << (rows * cols)) - 1) // ((1 << cols) - 1)
        col_last = col_first << (cols - 1)
        got = (~col_first, ~col_last)
        _MASKS[key] = got
    return got


def solve(data):
    tokens = data.split()
    if not tokens:
        return ""
    total = int(tokens[0])
    pos = 1
    answers = []
    append = answers.append
    table = _TABLE
    for _ in range(total):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        grid = tokens[pos:pos + rows]
        pos += rows
        open_cells = 0
        for row in grid:
            open_cells = (open_cells << cols) | int(row.translate(table), 2)
        flat = b"".join(grid)
        # Bit layout mirrors both axes: row 0 / column 0 sit at high bits,
        # so a flat index i maps to bit (rows*cols - 1 - i) mirrored per row.
        start = flat.find(83)  # 'S'
        goal = flat.find(69)  # 'E'
        sr, sc = divmod(start, cols)
        gr, gc = divmod(goal, cols)
        frontier = 1 << ((rows - 1 - sr) * cols + (cols - 1 - sc))
        goal_bit = 1 << ((rows - 1 - gr) * cols + (cols - 1 - gc))
        not_first, not_last = _masks(rows, cols)
        # Fold the open-cell mask into the edge masks once, so each BFS
        # layer is four shifts and three ANDs on the frontier alone.
        left_ok = not_first & open_cells
        right_ok = not_last & open_cells
        visited = frontier
        dist = 0
        while frontier and not frontier & goal_bit:
            frontier = (
                ((frontier << 1) & left_ok)
                | ((frontier >> 1) & right_ok)
                | ((frontier << cols) & open_cells)
                | ((frontier >> cols) & open_cells)
            ) & ~visited
            visited |= frontier
            dist += 1
        append(str(dist) if frontier else "-1")
    return "\n".join(answers) + "\n"


def main():
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if not names:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    for name in names:
        with open("/input/" + name, "rb") as fh:
            result = solve(fh.read())
        out = "/output/" + name[:-3] + ".out"
        try:
            with open(out, "w") as fh:
                fh.write(result)
        except FileNotFoundError:
            os.makedirs("/output", exist_ok=True)
            with open(out, "w") as fh:
                fh.write(result)


if __name__ == "__main__":
    main()
