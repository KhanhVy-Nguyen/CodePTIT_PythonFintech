import sys

def main():
    data = sys.stdin.buffer.read()
    L = len(data)
    CH = 1 << 20  # mỗi đoạn khoảng 1MB

    def gen():
        p = 0
        while p < L:
            q = p + CH
            if q >= L:
                q = L
            else:
                while q < L and data[q] > 32:  # không cắt đôi một số
                    q += 1
            a = list(map(int, data[p:q].split()))
            if a:
                yield a
            p = q

    g = gen()
    cur = next(g)
    t = cur[0]
    pos = 1
    out = []

    for _ in range(t):
        if pos == len(cur):
            cur = next(g); pos = 0
        n = cur[pos]; pos += 1

        best = []
        k = n
        while k > 0:
            if pos == len(cur):
                cur = next(g); pos = 0
            take = min(k, len(cur) - pos)
            seg = cur[pos:pos + take]
            pos += take
            k -= take

            seg.extend(best)
            best = []
            for _ in range(min(3, len(seg))):
                m = min(seg)
                best.append(m)
                seg.remove(m)

        out.append(str(sum(best)))

    sys.stdout.write("\n".join(out) + "\n")

main()