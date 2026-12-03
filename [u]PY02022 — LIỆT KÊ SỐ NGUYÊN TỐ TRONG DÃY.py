import sys

def main():
    d = sys.stdin.read().split()
    n = int(d[0])
    a = list(map(int, d[1:1+n]))

    LIM = max(a) + 1
    is_p = bytearray([1]) * LIM
    is_p[0] = 0
    if LIM > 1: is_p[1] = 0
    i = 2
    while i * i < LIM:
        if is_p[i]:
            is_p[i*i::i] = bytearray(len(range(i*i, LIM, i)))
        i += 1

    cnt = {}
    for x in a:
        if is_p[x]:
            cnt[x] = cnt.get(x, 0) + 1

    print("\n".join(f"{x} {c}" for x, c in cnt.items()))

main()