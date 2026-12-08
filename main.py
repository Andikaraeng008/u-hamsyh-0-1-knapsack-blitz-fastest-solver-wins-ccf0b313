import sys
from os import listdir, makedirs
from bisect import bisect_right


def cap_dp(W, items):
    # Prune per weight: a feasible set holds at most W//w items of weight w,
    # so only that many highest-value items of each weight can ever matter.
    if len(items) > 2 * W + 64:
        groups = {}
        for w, v in items:
            groups.setdefault(w, []).append(v)
        items = []
        for w, vs in groups.items():
            vs.sort(reverse=True)
            items += [(w, v) for v in vs[:W // w]]
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [x if x >= y + v else y + v
                  for x, y in zip(dp[w:], dp)]
    return dp[W]


def val_dp(W, items, total_v):
    inf = W + 1
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    cur = 0
    for w, v in items:
        cur += v
        dp[v:cur + 1] = [x if x <= y + w else y + w
                         for x, y in zip(dp[v:cur + 1], dp)]
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def mitm(W, items):
    h = len(items) // 2

    def subsets(part):
        pairs = [(0, 0)]
        for w, v in part:
            pairs += [(pw + w, pv + v) for pw, pv in pairs if pw + w <= W]
        return pairs

    right = subsets(items[h:])
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in subsets(items[:h]):
        i = bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def pareto(W, items):
    # Exact fallback: frontier of nondominated (weight, value) pairs.
    front = [(0, 0)]
    for w, v in items:
        merged = []
        i = j = 0
        shifted = [(fw + w, fv + v) for fw, fv in front if fw + w <= W]
        nf, ns = len(front), len(shifted)
        best = -1
        while i < nf or j < ns:
            if j >= ns or (i < nf and front[i][0] <= shifted[j][0]):
                p = front[i]
                i += 1
            else:
                p = shifted[j]
                j += 1
            if p[1] > best:
                best = p[1]
                merged.append(p)
        front = merged
    return front[-1][1]


def solve(W, items):
    items = [(w, v) for w, v in items if w <= W and v]
    if not items:
        return 0
    total_w = sum(w for w, v in items)
    total_v = sum(v for w, v in items)
    if total_w <= W:
        return total_v
    n = len(items)
    cap_cost = n * W
    val_cost = n * total_v
    if n <= 36 and (1 << ((n + 1) // 2)) * 24 < min(cap_cost, val_cost):
        return mitm(W, items)
    if min(cap_cost, val_cost) > 4000000:
        return pareto(W, items)
    if cap_cost <= val_cost:
        return cap_dp(W, items)
    return val_dp(W, items, total_v)


def main():
    if len(sys.argv) > 2:
        src, dst = sys.argv[1], sys.argv[2]
    else:
        name = listdir("/input")[0]
        src = "/input/" + name
        makedirs("/output", exist_ok=True)
        dst = "/output/" + name[:-3] + ".out"
    with open(src, "rb") as f:
        nums = list(map(int, f.read().split()))
    out = []
    i = 1
    for _ in range(nums[0]):
        n, W = nums[i], nums[i + 1]
        i += 2
        items = [(nums[j], nums[j + 1]) for j in range(i, i + 2 * n, 2)]
        i += 2 * n
        out.append(str(solve(W, items)))
    with open(dst, "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
