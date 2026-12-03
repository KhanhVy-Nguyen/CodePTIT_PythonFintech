import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    out = []
    for i in range(0, len(d) - 3, 4):
        a = d[i:i+4]
        if a == [0, 0, 0, 0]:
            break
        c = 0
        while not (a[0] == a[1] == a[2] == a[3]):
            a = [abs(a[0]-a[1]), abs(a[1]-a[2]),
                 abs(a[2]-a[3]), abs(a[3]-a[0])]
            c += 1
        out.append(str(c))
    print("\n".join(out))

main()