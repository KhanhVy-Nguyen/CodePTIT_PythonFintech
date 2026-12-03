import sys

def main():
    d = sys.stdin.read().split()
    n = int(d[0])
    s = set(map(int, d[1:1+n]))
    ans = 1
    while ans in s:
        ans += 1
    print(ans)

main()