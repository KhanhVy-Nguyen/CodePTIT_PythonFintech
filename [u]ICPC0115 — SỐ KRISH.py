import sys

FACT = [1] * 10
for i in range(1, 10):
    FACT[i] = FACT[i - 1] * i

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        s = data[k]
        total = sum(FACT[ord(c) - 48] for c in s)
        out.append("Yes" if total == int(s) else "No")
    print("\n".join(out))

main()