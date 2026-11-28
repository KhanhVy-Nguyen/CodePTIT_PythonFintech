import sys

def main():
    LIM = 10**18
    nums = []
    p2 = 1
    while p2 <= LIM:
        p3 = p2
        while p3 <= LIM:
            p5 = p3
            while p5 <= LIM:
                nums.append(p5)
                p5 *= 5
            p3 *= 3
        p2 *= 2
    nums.sort()
    pos = {v: i + 1 for i, v in enumerate(nums)}

    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        idx = pos.get(int(data[k]))
        out.append(str(idx) if idx else "Not in sequence")
    sys.stdout.write("\n".join(out) + "\n")

main()