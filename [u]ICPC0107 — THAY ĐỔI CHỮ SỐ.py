import sys

data = sys.stdin.read().split()
t, p = int(data[0]), 1
for _ in range(t):
    a, b, x1, x2 = data[p:p + 4]; p += 4
    lo, hi = min(a, b), max(a, b)
    mn = int(x1.replace(hi, lo)) + int(x2.replace(hi, lo))
    mx = int(x1.replace(lo, hi)) + int(x2.replace(lo, hi))
    print(mn, mx)