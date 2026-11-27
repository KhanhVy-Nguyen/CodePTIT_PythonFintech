import sys

lines = [l.strip() for l in sys.stdin if l.strip()]
n = int(lines[0])
g = lines[1:n + 1]

ans = 0
for row in g:                       # đếm theo hàng
    k = row.count('C')
    ans += k * (k - 1) // 2
for col in zip(*g):                 # đếm theo cột
    k = col.count('C')
    ans += k * (k - 1) // 2

print(ans)