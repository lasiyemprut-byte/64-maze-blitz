"""64-Maze Blitz entry: fastest exact shortest-path solver for grid mazes.

Reads the single batch file in the input directory (MAKEFUN_INPUT_DIR,
or /input in a container) and writes one answer line per maze to the
output directory (MAKEFUN_OUTPUT_DIR, or /output in a container).
Standard input is closed and standard output is not read during grading,
so this program only uses the files.

Solver: bidirectional BFS over a flat grid padded with walls. Visited
state is encoded in the grid bytes themselves ('F' forward, 'B'
backward), distances in one signed list (forward distance+1 positive,
backward distance+1 negative); each step expands the smaller frontier
layer. The first meeting of the two searches yields the shortest path.
"""

import os


def solve_one(grid, width, start, end):
    """Bidirectional BFS on a flat padded grid (bytes).

    Visited state is encoded in the grid itself: 46 ('.') = open and
    unvisited, 35 ('#') = wall, 70 ('F') = visited forward, 66 ('B') =
    visited backward. Distances live in one list (forward distance+1
    positive, backward distance+1 negative). Each step expands the
    smaller frontier layer; the first meeting yields the shortest path.
    Encoding visited state in the grid halves per-neighbour array
    lookups (one grid read instead of a dist read plus a grid read).
    The grid is scratch built per maze, so mutating it is safe.
    Returns the fewest 4-directional steps, or -1 if unreachable.
    """
    if start == end:
        return 0
    dist = [0] * len(grid)
    dist[start] = 1
    dist[end] = -1
    grid[start] = 70  # 'F'
    grid[end] = 66  # 'B'
    qf = [start]
    qb = [end]
    qfa = qf.append
    qba = qb.append
    hf = hb = 0
    w = width
    while hf < len(qf) and hb < len(qb):
        if len(qf) - hf <= len(qb) - hb:
            # expand one forward layer; neighbours inlined (no per-cell
            # tuple) and append bound to a local
            layer_end = len(qf)
            while hf < layer_end:
                cur = qf[hf]
                hf += 1
                v = dist[cur]
                nv = v + 1
                nxt = cur - 1
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 70
                    dist[nxt] = nv
                    qfa(nxt)
                elif g == 66:
                    return v - dist[nxt] - 1
                nxt = cur + 1
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 70
                    dist[nxt] = nv
                    qfa(nxt)
                elif g == 66:
                    return v - dist[nxt] - 1
                nxt = cur - w
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 70
                    dist[nxt] = nv
                    qfa(nxt)
                elif g == 66:
                    return v - dist[nxt] - 1
                nxt = cur + w
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 70
                    dist[nxt] = nv
                    qfa(nxt)
                elif g == 66:
                    return v - dist[nxt] - 1
        else:
            # expand one backward layer
            layer_end = len(qb)
            while hb < layer_end:
                cur = qb[hb]
                hb += 1
                v = dist[cur]
                nv = v - 1
                nxt = cur - 1
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 66
                    dist[nxt] = nv
                    qba(nxt)
                elif g == 70:
                    return -v + dist[nxt] - 1
                nxt = cur + 1
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 66
                    dist[nxt] = nv
                    qba(nxt)
                elif g == 70:
                    return -v + dist[nxt] - 1
                nxt = cur - w
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 66
                    dist[nxt] = nv
                    qba(nxt)
                elif g == 70:
                    return -v + dist[nxt] - 1
                nxt = cur + w
                g = grid[nxt]
                if g == 46:
                    grid[nxt] = 66
                    dist[nxt] = nv
                    qba(nxt)
                elif g == 70:
                    return -v + dist[nxt] - 1
    return -1


def main():
    # Mounts are exposed as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR on every
    # driver (on the process driver they are host directories; in a
    # container they are /input and /output). Fall back to the container
    # paths when the variables are unset.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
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
