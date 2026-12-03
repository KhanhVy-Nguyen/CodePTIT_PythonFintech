import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0]); idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx]); idx += 1
        a = data[idx:idx+n]; idx += n

        # Boyer-Moore Voting: tìm ứng viên
        cand, cnt = None, 0
        for x in a:
            if cnt == 0:
                cand, cnt = x, 1
            elif x == cand:
                cnt += 1
            else:
                cnt -= 1

        # Kiểm tra lại ứng viên
        if a.count(cand) > n // 2:
            out.append(cand.decode())
        else:
            out.append("NO")
    print("\n".join(out))

main()