import os

# Byte translation for the bitset search: walls and row breaks become the
# digit 0, every open cell becomes the digit 1, so the translated bytes
# read as a binary number with one bit per cell.
_BITS = bytes(48 if i in (10, 35) else 49 for i in range(256))


def solve_bfs(chunk, cols, start_at, goal_at):
    # The chunk already carries a newline at the end of every row but the
    # last; with a row of newlines above and below, those newlines serve
    # as the wall border, so neighbours are plain index offsets and no
    # bounds checks are needed. A list of ints indexes faster than a
    # bytearray in the inner loop.
    width = cols + 1
    pad = b"\n" * width
    grid = list(pad + chunk + pad)
    start = start_at + width
    goal = goal_at + width
    grid[start] = 1
    grid[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    g = grid
    w = width
    # Search from both ends, widening the smaller frontier one level at a
    # time. A neighbour already reached from the other end must sit on
    # that end's current frontier level (anything closer would have been
    # met when it was first reached), so the first meeting gives the
    # shortest length as dist_a + dist_b with no distance table needed.
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            cur = front_a
            code = 1
            other = 2
            dist_a += 1
            expand_a = True
        else:
            cur = front_b
            code = 2
            other = 1
            dist_b += 1
            expand_a = False
        nxt = []
        append = nxt.append
        for u in cur:
            v = u - 1
            c = g[v]
            if c == 46:
                g[v] = code
                append(v)
            elif c == other:
                return dist_a + dist_b
            v = u + 1
            c = g[v]
            if c == 46:
                g[v] = code
                append(v)
            elif c == other:
                return dist_a + dist_b
            v = u - w
            c = g[v]
            if c == 46:
                g[v] = code
                append(v)
            elif c == other:
                return dist_a + dist_b
            v = u + w
            c = g[v]
            if c == 46:
                g[v] = code
                append(v)
            elif c == other:
                return dist_a + dist_b
        if expand_a:
            front_a = nxt
        else:
            front_b = nxt
    return -1


def solve_bitset(chunk, cols, start_at, goal_at, manhattan):
    # One bit per cell in a Python integer; a whole frontier widens with
    # four shifts. This wins on open grids, where the frontier is wide
    # and the path short, and loses badly in long corridors, where each
    # level still costs a pass over the whole grid. The caller only picks
    # it for low wall density and a short estimated path, and the checks
    # below bail out to the plain search (returning None) if the maze
    # turns out to be a corridor after all.
    width = cols + 1
    pad = b"\n" * width
    raw = pad + chunk + pad
    size = len(raw)
    open_mask = int(raw.translate(_BITS), 2)
    # Cell i sits at bit size-1-i; the four shifts are symmetric, so the
    # reversal changes nothing.
    front_a = 1 << (size - 1 - start_at - width)
    front_b = 1 << (size - 1 - goal_at - width)
    seen_a = front_a
    seen_b = front_b
    avail_a = open_mask ^ front_a
    avail_b = open_mask ^ front_b
    dist_a = 0
    dist_b = 0
    limit = 2 * manhattan + 256
    w = width
    while front_a and front_b:
        dist_a += 1
        front_a = ((front_a << 1) | (front_a >> 1) |
                   (front_a << w) | (front_a >> w)) & avail_a
        if front_a & seen_b:
            return dist_a + dist_b
        seen_a |= front_a
        avail_a ^= front_a
        if not front_a:
            break
        dist_b += 1
        front_b = ((front_b << 1) | (front_b >> 1) |
                   (front_b << w) | (front_b >> w)) & avail_b
        if front_b & seen_a:
            return dist_a + dist_b
        seen_b |= front_b
        avail_b ^= front_b
        total = dist_a + dist_b
        if total > limit:
            return None
        if total >= 128 and total % 64 == 0:
            if front_a.bit_count() < 40 and front_b.bit_count() < 40:
                return None
    return -1


def solve(chunk):
    nl = chunk.find(b"\n")
    cols = nl if nl >= 0 else len(chunk)
    rows = (len(chunk) + 1) // (cols + 1)
    start_at = chunk.find(b"S")
    goal_at = chunk.find(b"E")
    cells = rows * cols
    walls = chunk.count(b"#")
    if walls * 5 <= cells:
        sr, sc = divmod(start_at, cols + 1)
        er, ec = divmod(goal_at, cols + 1)
        manhattan = abs(sr - er) + abs(sc - ec)
        # Cost model, in nanoseconds scaled by ten: a bitset level costs
        # about 500 ns plus 0.2 ns per cell and there are roughly
        # manhattan levels; the plain search costs about 255 ns per open
        # cell. Take the bitset only when it is clearly cheaper.
        if manhattan * (5000 + 2 * cells) < 2295 * (cells - walls):
            answer = solve_bitset(chunk, cols, start_at, goal_at, manhattan)
            if answer is not None:
                return answer
    return solve_bfs(chunk, cols, start_at, goal_at)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(chunk)) for chunk in data.rstrip(b"\n").split(b"\n\n")]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()
