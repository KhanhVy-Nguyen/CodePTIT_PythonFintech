import sys

def main():
    d = sys.stdin.buffer.read().split()
    t = int(d[0]); p = 1
    out = []
    for _ in range(t):
        n, m, k = int(d[p]), int(d[p+1]), int(d[p+2]); p += 3
        a = list(map(int, d[p:p+n])); p += n
        b = list(map(int, d[p:p+m])); p += m
        c = list(map(int, d[p:p+k])); p += k

        i = j = l = 0
        res = []
        while i < n and j < m and l < k:
            x, y, z = a[i], b[j], c[l]
            if x == y == z:
                res.append(str(x))
                i += 1; j += 1; l += 1
            else:
                mn = min(x, y, z)
                if x == mn: i += 1
                if y == mn: j += 1
                if z == mn: l += 1
        out.append(" ".join(res) if res else "NO")
    print("\n".join(out))

main()