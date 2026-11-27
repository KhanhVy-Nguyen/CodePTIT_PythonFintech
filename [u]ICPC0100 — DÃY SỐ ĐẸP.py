import sys

data = list(map(int, sys.stdin.read().split()))
t, p = data[0], 1
for _ in range(t):
    n = data[p]; a = data[p + 1:p + 1 + n]; p += 1 + n
    cnt = 0
    for x, y in zip(a, a[1:]):
        lo, hi = min(x, y), max(x, y)
        while lo * 2 < hi:
            lo *= 2
            cnt += 1
    print(cnt)