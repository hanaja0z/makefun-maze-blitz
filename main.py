import os
import sys

# '#' -> '0', every other byte -> '1', so a maze row becomes a binary string
# that int(..., 2) turns into a bitmask in C speed.
_TABLE = bytes(48 if i == 35 else 49 for i in range(256))
_MASKS = {}


def _masks(rows, cols):
    key = (rows, cols)
    got = _MASKS.get(key)
    if got is None:
        col_first = 0
        col_last = 0
        for r in range(rows):
            col_first |= 1 << (r * cols)
            col_last |= 1 << (r * cols + cols - 1)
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
        start = flat.find(83)  # 'S'
        goal = flat.find(69)  # 'E'
        # Bit layout mirrors both axes: row 0 / column 0 sit at high bits.
        sr, sc = divmod(start, cols)
        gr, gc = divmod(goal, cols)
        frontier = 1 << ((rows - 1 - sr) * cols + (cols - 1 - sc))
        goal_bit = 1 << ((rows - 1 - gr) * cols + (cols - 1 - gc))
        not_first, not_last = _masks(rows, cols)
        visited = frontier
        dist = 0
        while frontier and not frontier & goal_bit:
            frontier = (
                ((frontier << 1) & not_first)
                | ((frontier >> 1) & not_last)
                | (frontier << cols)
                | (frontier >> cols)
            ) & open_cells & ~visited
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
