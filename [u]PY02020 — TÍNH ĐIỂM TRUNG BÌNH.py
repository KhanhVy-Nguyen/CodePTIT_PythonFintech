import sys

def main():
    d = sys.stdin.read().split()
    n = int(d[0])
    a = list(map(float, d[1:1+n]))
    lo, hi = min(a), max(a)
    b = [x for x in a if x != lo and x != hi]
    print(f"{sum(b) / len(b):.2f}")

main()