import sys

def normalize(s):
    s = s.strip()
    if b'\t' in s:
        s = s.replace(b'\t', b' ')
    while b'  ' in s:
        s = s.replace(b'  ', b' ')
    return s

def kth_space(s, k):
    # vị trí dấu cách thứ k (đếm từ 1)
    CH = 4096
    i = 0
    while True:
        c = s.count(b' ', i, i + CH)
        if c >= k:
            break
        k -= c
        i += CH
    p = i - 1
    for _ in range(k):
        p = s.find(b' ', p + 1)
    return p

def main():
    rd = sys.stdin.buffer.readline
    w = sys.stdout.buffer.write

    def next_nonempty():
        line = rd()
        while line and not line.strip():
            line = rd()
        return line

    t = int(next_nonempty())
    for _ in range(t):
        n, d = map(int, next_nonempty().split())

        # đọc đủ n số (phòng khi dãy bị xuống dòng)
        s = normalize(next_nonempty())
        while s.count(b' ') + 1 < n:
            more = rd()
            if not more:
                break
            more = normalize(more)
            if more:
                s = s + b' ' + more

        if d >= n:
            w(s); w(b'\n')
        else:
            p = kth_space(s, d)
            w(s[p + 1:]); w(b' '); w(s[:p]); w(b'\n')
        del s

main()