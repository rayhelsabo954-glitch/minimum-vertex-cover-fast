# Minimum vertex cover via maximum independent set, over bitmasks.
# Reads the single /input/<id>.in file, writes /output/<id>.out, one exact
# cover size per graph. Standard library only.
#
# Per graph: split into connected components (a disjoint union of cycles or
# cliques is then trivial instead of exponential), repeatedly take every
# vertex of degree <= 1 into the independent set (always safe: a leaf can
# replace its neighbour), and solve what is left as a maximum clique in the
# complement graph with a bitset branch and bound (BBMC): candidates are a
# Python int bitmask, a greedy colouring of the complement bounds how many
# more vertices any branch can add, and branches that cannot beat the best
# clique found are pruned. Cover size = N - (independent set size).
# Revision: hot-loop locals in expand() avoid repeated global/list lookups.
import os
import sys

BIT = [1 << i for i in range(40)]


def alpha(adj, n):
    """Size of a maximum independent set of the graph with adjacency masks."""
    total = 0
    rest = (1 << n) - 1
    while rest:
        # One connected component, grown by bitmask frontier expansion.
        comp = rest & -rest
        frontier = comp
        rest &= ~comp
        while frontier:
            nb = 0
            f = frontier
            while f:
                l = f & -f
                nb |= adj[l.bit_length() - 1]
                f ^= l
            frontier = nb & rest
            comp |= frontier
            rest &= ~frontier
        if comp & (comp - 1) == 0:  # isolated vertex
            total += 1
            continue
        # Leaf reduction: degree <= 1 vertices join the independent set.
        mask = comp
        taken = 0
        while mask:
            m = mask
            leaf = -1
            while m:
                l = m & -m
                v = l.bit_length() - 1
                m ^= l
                if (adj[v] & mask).bit_count() <= 1:
                    leaf = v
                    break
            if leaf < 0:
                break
            taken += 1
            mask &= ~(adj[leaf] | BIT[leaf])
        if not mask:
            total += taken
            continue
        # Maximum clique in the complement graph, restricted to mask.
        full = (1 << n) - 1
        cadj = [full & ~adj[v] & ~BIT[v] for v in range(n)]
        best = [taken]
        cadj_local = cadj
        bit_local = BIT

        def expand(p, depth):
            # Greedy colouring of p in the complement graph; order packs
            # vertex | colour << 6, colours non-decreasing along the list.
            order = []
            q = p
            colour = 0
            while q:
                colour += 1
                avail = q
                c = colour << 6
                while avail:
                    l = avail & -avail
                    v = l.bit_length() - 1
                    order.append(v | c)
                    q &= ~l
                    avail &= ~l & ~cadj_local[v]
            b = best[0]
            for i in range(len(order) - 1, -1, -1):
                x = order[i]
                if depth + (x >> 6) <= b:
                    return
                v = x & 63
                new_p = p & cadj_local[v]
                if new_p:
                    expand(new_p, depth + 1)
                    b = best[0]
                elif depth + 1 > b:
                    b = depth + 1
                    best[0] = b
                p &= ~bit_local[v]

        expand(mask, taken)
        total += best[0]
    return total


def solve(data):
    it = iter(map(int, data.split()))
    t = next(it, 0)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        if m == 0:
            out.append("0")
            continue
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= BIT[v]
            adj[v] |= BIT[u]
        out.append(str(n - alpha(adj, n)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    names = os.listdir("/input") if os.path.isdir("/input") else []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(solve(data))
    else:  # local sample check; grading always provides /input
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
