import sys
from collections import Counter
from itertools import repeat

data = sys.stdin.read().split()
t, p = int(data[0]), 1
out = []
for _ in range(t):
    n = int(data[p]); a = list(map(int, data[p + 1:p + 1 + n])); p += 1 + n
    right = Counter(a)
    ans = 0
    for j, x in enumerate(a):          # a[j] là phần tử ở giữa
        right[x] -= 1                  # right = các phần tử đứng sau j
        # đếm cặp i < j < k với a[i] + a[k] = -x
        ans += sum(map(right.get, map((-x).__sub__, a[:j]), repeat(0)))
    out.append(ans)
print('\n'.join(map(str, out)))