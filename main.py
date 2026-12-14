import os

# Bit-parallel BFS: each maze is packed into a Python int (one bit per cell,
# with a one-column wall border on each side so left/right shifts cannot wrap
# to the next row). Expanding a whole BFS frontier is a few big-int ops.
TABLE = bytes(48 if i == 35 else 49 for i in range(256))  # '#' -> '0', else '1'


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        r, c = lines[pos].split()
        r = int(r)
        c = int(c)
        pos += 1
        rows = lines[pos:pos + r]
        pos += r
        w = c + 2
        grid = b"".join(rows)
        s = grid.index(83)  # 'S'
        e = grid.index(69)  # 'E'
        sr, sc = divmod(s, c)
        er, ec = divmod(e, c)
        # Column order is mirrored (int(...,2) puts the first char at the
        # highest bit); adjacency is unaffected.
        start = 1 << (sr * w + (c - sc))
        goal = 1 << (er * w + (c - ec))
        open_mask = 0
        shift = 1
        for row in rows:
            open_mask |= int(row.translate(TABLE), 2) << shift
            shift += w
        remaining = open_mask ^ start
        frontier = start
        dist = 0
        ans = -1
        while frontier:
            if frontier & goal:
                ans = dist
                break
            frontier = (
                (frontier << 1) | (frontier >> 1)
                | (frontier << w) | (frontier >> w)
            ) & remaining
            remaining ^= frontier
            dist += 1
        out.append(str(ans))
    return "\n".join(out) + "\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    result = solve(data)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
