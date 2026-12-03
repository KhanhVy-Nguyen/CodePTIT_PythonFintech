from math import *
from re import *
import sys

#===NNKhanhVyB25DCTC140===

data = sys.stdin.read().split()
idx = 0
t = int(data[idx])
idx = 1

for _ in range(t):
    p, q, x1, x2 = data[idx : idx + 4]
    idx += 4
    low = str(min(p, q))
    high = str(max(p, q))

    max_val = int(x1.replace(low, high)) + int(x2.replace(low, high))
    min_val = int(x1.replace(high, low)) + int(x2.replace(high, low))

    print(min_val, max_val)


# import sys

# data = sys.stdin.read().split()
# t, p = int(data[0]), 1
# for _ in range(t):
#     a, b, x1, x2 = data[p:p + 4]; p += 4
#     lo, hi = min(a, b), max(a, b)
#     mn = int(x1.replace(hi, lo)) + int(x2.replace(hi, lo))
#     mx = int(x1.replace(lo, hi)) + int(x2.replace(lo, hi))
#     print(mn, mx)