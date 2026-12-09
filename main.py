"""64-Maze Blitz entry: fastest exact shortest-path solver for grid mazes.

Reads the single batch file in /input (<id>.in), writes one answer line per
maze to /output/<id>.out. Standard input is closed and standard output is
not read during grading, so this program only uses the files.

E1 baseline: layer-by-layer BFS over a flat grid padded with walls
(mirrors the house reference design).
"""

import os

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def solve_one(grid, width, start, end):
    """BFS distance from start to end on a flat padded grid (bytes).

    grid: bytearray of length height*width, walls are '#'.
    Returns the fewest 4-directional steps, or -1 if unreachable.
    """
    if start == end:
        return 0
    dist = [-1] * len(grid)
    dist[start] = 0
    q = [start]
    head = 0
    while head < len(q):
        cur = q[head]
        head += 1
        nd = dist[cur] + 1
        nxt = cur - 1
        if grid[nxt] != WALL and dist[nxt] < 0:
            if nxt == end:
                return nd
            dist[nxt] = nd
            q.append(nxt)
        nxt = cur + 1
        if grid[nxt] != WALL and dist[nxt] < 0:
            if nxt == end:
                return nd
            dist[nxt] = nd
            q.append(nxt)
        nxt = cur - width
        if grid[nxt] != WALL and dist[nxt] < 0:
            if nxt == end:
                return nd
            dist[nxt] = nd
            q.append(nxt)
        nxt = cur + width
        if grid[nxt] != WALL and dist[nxt] < 0:
            if nxt == end:
                return nd
            dist[nxt] = nd
            q.append(nxt)
    return -1


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    in_name = names[0]
    case_id = in_name[:-3]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()

    lines = data.split(b"\n")
    t = int(lines[0])
    pos = 1
    answers = []
    for _ in range(t):
        r, c = lines[pos].split()
        r = int(r)
        c = int(c)
        pos += 1
        rows = lines[pos:pos + r]
        pos += r
        # flat padded grid: (r+2) rows of (c+2), walls around the border
        w = c + 2
        grid = bytearray(b"#" * (w * (r + 2)))
        start = end = -1
        for i, row in enumerate(rows):
            base = (i + 1) * w + 1
            grid[base:base + c] = row
            s = row.find(b"S")
            if s >= 0:
                start = base + s
            e = row.find(b"E")
            if e >= 0:
                end = base + e
        answers.append(str(solve_one(grid, w, start, end)))

    with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
        f.write("\n".join(answers).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
