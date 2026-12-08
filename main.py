import os
import sys
from bisect import bisect_right

def weight_dp(items, W):
    dp = [0] * (W + 1)
    n = len(items)
    groups = {}
    for w, v in items:
        if w in groups:
            groups[w].append(v)
        else:
            groups[w] = [v]
    if len(groups) < 0.7 * n:
        for w, vals in groups.items():
            vals.sort(reverse=True)
            pref = [0]
            s = 0
            for v in vals:
                s += v
                pref.append(s)
            max_t = len(vals)
            lim = W // w
            if max_t > lim:
                max_t = lim
            old = dp
            dp = old[:]
            for t in range(1, max_t + 1):
                tw = t * w
                pv = pref[t]
                cand = [x + pv for x in old[:W + 1 - tw]]
                dp[tw:] = list(map(max, dp[tw:], cand))
    else:
        for w, v in items:
            dp[w:] = list(map(max, dp[w:], [x + v for x in dp[:W + 1 - w]]))
    return dp[W]


def value_dp(items, W, S):
    inf = W + 1
    dp = [inf] * (S + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = list(map(min, dp[v:], [x + w for x in dp[:S + 1 - v]]))
    ans = 0
    for val in range(S, -1, -1):
        if dp[val] <= W:
            ans = val
            break
    return ans


def mitm(items, W):
    n = len(items)
    n1 = n // 2
    left = items[:n1]
    right = items[n1:]

    def enum(part):
        subs = [(0, 0)]
        for w, v in part:
            subs += [(a + w, b + v) for a, b in subs if a + w <= W]
        subs.sort()
        pruned = []
        best = -1
        for a, b in subs:
            if b > best:
                best = b
                pruned.append((a, b))
        return pruned

    L = enum(left)
    R = enum(right)
    rw = [a for a, b in R]
    rv = [b for a, b in R]
    best = 0
    for w1, v1 in L:
        i = bisect_right(rw, W - w1) - 1
        if i >= 0:
            tot = v1 + rv[i]
            if tot > best:
                best = tot
    return best


def solve_case(items, W):
    n = len(items)
    if n == 0 or W == 0:
        return 0
    sw = 0
    sv = 0
    for w, v in items:
        sw += w
        sv += v
    if sw <= W:
        return sv
    costW = n * (W + 1) if W <= 2000000 else None
    costV = n * (sv + 1) if sv <= 2000000 else None
    costM = 1 << (n // 2) if n <= 34 else None
    best = None
    method = 0
    if costW is not None:
        best = costW
        method = 0
    if costV is not None and (best is None or costV < best):
        best = costV
        method = 1
    if costM is not None and (best is None or costM < best):
        best = costM
        method = 2
    if method == 0:
        return weight_dp(items, W)
    if method == 1:
        return value_dp(items, W, sv)
    if method == 2:
        return mitm(items, W)
    if W <= 2000000:
        return weight_dp(items, W)
    if sv <= 2000000:
        return value_dp(items, W, sv)
    return mitm(items, W)


def main():
    if len(sys.argv) >= 3:
        in_path = sys.argv[1]
        out_path = sys.argv[2]
    else:
        names = os.listdir('/input')
        name = names[0]
        in_path = '/input/' + name
        stem = name.rsplit('.', 1)[0]
        out_path = '/output/' + stem + '.out'
    with open(in_path, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    idx = 0
    T = nums[0]
    idx = 1
    answers = []
    for _ in range(T):
        N = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(N):
            w = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if w <= W and v > 0:
                items.append((w, v))
        answers.append(str(solve_case(items, W)))
    out = '\n'.join(answers) + '\n'
    d = os.path.dirname(out_path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out_path, 'wb') as f:
        f.write(out.encode())


if __name__ == '__main__':
    main()

