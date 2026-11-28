import sys

F = [0, 1, 1]
for i in range(3, 93):
    F.append(F[-1] + F[-2])

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        a = int(data[1 + 2 * i])
        b = int(data[2 + 2 * i])
        out.append(" ".join(map(str, F[a:b + 1])))
    print("\n".join(out))

main()