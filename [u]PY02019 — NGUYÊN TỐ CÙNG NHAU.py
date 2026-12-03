import sys
from math import gcd

def main():
    d = sys.stdin.read().split()
    n = int(d[0])
    a = sorted(map(int, d[1:1+n]))
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            if gcd(a[i], a[j]) == 1:
                out.append(f"{a[i]} {a[j]}")
    print("\n".join(out))

main()