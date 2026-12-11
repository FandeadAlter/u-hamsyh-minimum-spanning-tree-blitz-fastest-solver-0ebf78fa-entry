import os
import sys

# Kruskal over edges sorted by weight.  The sort is the C-implemented
# list sort over edge indices keyed by the weight list, which measured
# faster than sorting (weight, u, v) tuples, packed integers, a heap
# based Prim, or a relabelling union-find on sparse, dense,
# repeated-weight, chain, star and disconnected graphs at the
# contest limits (50,000 vertices, 100,000 edges).  For large inputs
# the numbers are parsed by the C JSON scanner after turning the
# space/newline separators into commas; that measured faster than
# map(int, data.split()) by more than the json import costs, while
# small inputs keep the plain split parse and skip the import.

_TRANS = bytes.maketrans(b" \n", b",,")


def solve(data):
    if len(data) > 65536:
        from json import loads

        nums = loads(b"[" + data.translate(_TRANS).rstrip(b",") + b"]")
    else:
        nums = list(map(int, data.split()))
    if not nums:
        return -1
    n = nums[0]
    if n <= 1:
        return 0
    ws = nums[4::3]
    us = nums[2::3]
    vs = nums[3::3]
    order = sorted(range(len(ws)), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for i in order:
        u = us[i]
        v = vs[i]
        # Find roots with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += ws[i]
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
