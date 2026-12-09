# Ember Knapsack — exact 0/1 knapsack solver (make.fun bounty
# "0/1 Knapsack Blitz: Fastest Solver Wins").
#
# Reads one batch from /input/<id>.in, writes answers to /output/<id>.out.
# (Standard input is closed and standard output is not read by the grader.)
#
# Per case it picks the cheapest exact method among the four bounds the
# rules guarantee every case meets (n = usable items, W = capacity):
#   1. all usable items fit            -> their total value
#   2. n <= 30                          -> meet in the middle
#   3. n * W <= 2,000,000               -> DP over capacities
#   4. n * total value <= 2,000,000     -> DP over values (min weight per value)
# A Pareto-frontier pass is kept as a fallback for any case meeting none.
# Pure Python 3.13 standard library, deterministic, no network.

import os
import sys

CAP = 2_000_000


def solve_case(n, W, items):
    # Usable items only: weight at most W. (Weight >= 1, value >= 0.)
    items = [(w, v) for (w, v) in items if w <= W]
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = sum(w for w, _ in items)
    total_v = sum(v for _, v in items)
    if total_w <= W:
        return total_v
    if n <= 30:
        return meet_in_middle(items, W)
    if n * W <= CAP:
        return dp_capacity(items, W)
    if n * total_v <= CAP:
        return dp_value(items, W)
    return pareto(items, W)


def dp_capacity(items, W):
    # dp[c] = best value with capacity exactly c (or at most c, monotone).
    neg = -1
    dp = [0] * (W + 1)
    for w, v in items:
        # iterate down so each item is used at most once
        for c in range(W, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def dp_value(items, W):
    # dp[v] = minimum weight achieving value v (INF if impossible).
    total_v = sum(v for _, v in items)
    INF = 10 ** 30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        if v == 0:
            continue
        for val in range(total_v, v - 1, -1):
            nw = dp[val - v] + w
            if nw < dp[val]:
                dp[val] = nw
    best = 0
    for val in range(total_v + 1):
        if dp[val] <= W:
            best = val
    return best


def meet_in_middle(items, W):
    half = len(items) // 2
    left = subsets(items[:half])
    right = subsets(items[half:])
    # right: keep only Pareto-optimal (weight asc, value strictly increasing)
    right.sort()
    rw, rv = [], []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    import bisect
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect.bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def subsets(items):
    out = [(0, 0)]
    for w, v in items:
        out += [(ow + w, ov + v) for (ow, ov) in out]
    return out


def pareto(items, W):
    # frontier of (weight, value) pairs, no pair dominated by another.
    frontier = [(0, 0)]
    for w, v in items:
        cand = [(ow + w, ov + v) for (ow, ov) in frontier if ow + w <= W]
        merged = sorted(frontier + cand)
        new = []
        best_v = -1
        for ow, ov in merged:
            if ov > best_v:
                new.append((ow, ov))
                best_v = ov
        frontier = new
    return max(v for _, v in frontier)


def main():
    # The grader mounts the case at /input and the answers at /output; under
    # a local (process-driver) run those are host directories named by env.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    if len(names) != 1:
        # The grader mounts exactly one file; be strict but harmless.
        names = sorted(names)[:1]
    name = names[0]
    with open(os.path.join(in_dir, name), "r") as f:
        data = f.read().split()
    it = iter(data)
    t = int(next(it))
    answers = []
    for _ in range(t):
        n = int(next(it))
        W = int(next(it))
        items = []
        for _ in range(n):
            w = int(next(it))
            v = int(next(it))
            items.append((w, v))
        answers.append(str(solve_case(n, W, items)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


main()
