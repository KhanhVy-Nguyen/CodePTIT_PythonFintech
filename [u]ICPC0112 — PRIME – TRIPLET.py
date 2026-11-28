import sys
from bisect import bisect_left
from itertools import compress

def main():
    M = 10**6 + 7
    s = bytearray([1]) * M
    s[0] = s[1] = 0
    i = 2
    while i * i < M:
        if s[i]:
            s[i*i::i] = bytes(len(range(i*i, M, i)))
        i += 1

    tops = []   # số lớn nhất (p+6) của mỗi Prime-Triplet, tăng dần
    for p in compress(range(M - 6), s[:M - 6]):
        if s[p + 6]:
            if s[p + 2]:
                tops.append(p + 6)   # dạng (p, p+2, p+6)
            if s[p + 4]:
                tops.append(p + 6)   # dạng (p, p+4, p+6)

    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        n = int(data[k])
        out.append(str(bisect_left(tops, n)))   # đếm các bộ có p+6 < n
    sys.stdout.write("\n".join(out) + "\n")

main()