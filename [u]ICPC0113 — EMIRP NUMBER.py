import sys
from itertools import compress

def main():
    M = 10**6
    s = bytearray([1]) * M
    s[0] = s[1] = 0
    i = 2
    while i * i < M:
        if s[i]:
            s[i*i::i] = bytes(len(range(i*i, M, i)))
        i += 1

    pairs = []   # (k, rev, "k rev") với k < rev, xếp theo k tăng dần
    for k in compress(range(M), s):
        r = int(str(k)[::-1])
        if r > k and r < M and s[r]:
            pairs.append((k, r, f"{k} {r}"))

    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for j in range(1, t + 1):
        n = int(data[j])
        res = []
        for k, r, txt in pairs:
            if k >= n:
                break
            if r < n:
                res.append(txt)
        out.append(" ".join(res))
    sys.stdout.write("\n".join(out) + "\n")

main()