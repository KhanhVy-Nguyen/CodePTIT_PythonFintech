import sys

data = sys.stdin.read().split()
idx = 0
t = int(data[idx]); idx += 1

for _ in range(t):
    n = int(data[idx]); idx += 1
    cnt = [0] * 1001
    for _ in range(n):
        cnt[int(data[idx])] += 1
        idx += 1

    best = 1
    for v in range(1, 1001):
        if cnt[v] > cnt[best]:
            best = v
    print(best)