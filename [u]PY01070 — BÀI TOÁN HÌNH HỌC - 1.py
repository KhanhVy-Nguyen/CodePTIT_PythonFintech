import sys
from bisect import bisect_left, bisect_right

def solve(pts, K):
    n = len(pts)
    if K > n - 3:                       # tối đa n-3 điểm nằm trong
        return "NO"
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i + 1, n):
            ax, ay = pts[j][0] - xi, pts[j][1] - yi
            const, L, R, cand = 0, [], [], []
            for m in range(n):
                dx, dy = pts[m][0] - xi, pts[m][1] - yi
                cr = ax * dy - ay * dx            # m nằm bên nào của đường thẳng ij
                dd, ad = dx * dx + dy * dy, ax * dx + ay * dy
                if cr == 0:                       # m thẳng hàng với i, j
                    if ad > dd:                   # nằm giữa i và j → luôn ở trong
                        const += 1
                    continue
                num, den = dd - ad, 2 * cr        # vị trí tâm đường tròn qua i, j, m
                if den < 0:
                    num, den = -num, -den
                key = (num << 52) // den          # so sánh phân số chính xác bằng số nguyên
                (L if cr > 0 else R).append(key)
                if m > j:
                    cand.append(key)
            L.sort(); R.sort()
            for key in cand:                      # đường tròn qua i, j, k
                if const + bisect_left(L, key) + len(R) - bisect_right(R, key) == K:
                    return "YES"
    return "NO"

data = sys.stdin.read().split()
t, p = int(data[0]), 1
for _ in range(t):
    n, k = int(data[p]), int(data[p + 1]); p += 2
    pts = [(int(data[p + 2*i]), int(data[p + 2*i + 1])) for i in range(n)]
    p += 2 * n
    print(solve(pts, k))