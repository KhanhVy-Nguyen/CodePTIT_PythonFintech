import sys
from math import prod

def main():
    d = sys.stdin.read().split()
    t = int(d[0]); p = 1
    out = []
    for _ in range(t):
        n = int(d[p]); p += 1
        a = d[p:p+n]; p += n
        a.sort(key=lambda s: (prod(map(int, s)), int(s)))
        out.append(" ".join(str(int(s)) for s in a))
    print("\n".join(out))

main()