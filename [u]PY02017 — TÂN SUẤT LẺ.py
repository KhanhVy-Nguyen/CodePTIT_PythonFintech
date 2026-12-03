import sys

def main():
    d = sys.stdin.buffer.read().split()
    t = int(d[0]); i = 1
    out = []
    for _ in range(t):
        n = int(d[i]); i += 1
        r = 0
        for v in d[i:i+n]:
            r ^= int(v)
        i += n
        out.append(str(r))
    print("\n".join(out))

main()