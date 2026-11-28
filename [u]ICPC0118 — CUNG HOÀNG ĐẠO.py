import sys

START = [0, 20, 19, 21, 20, 21, 21, 23, 23, 23, 23, 23, 22]
SIGN = ["", "Bao Binh", "Song Ngu", "Bach Duong", "Kim Nguu", "Song Tu",
        "Cu Giai", "Su Tu", "Xu Nu", "Thien Binh", "Thien Yet",
        "Nhan Ma", "Ma Ket"]

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        d = int(data[1 + 2 * i])
        m = int(data[2 + 2 * i])
        if d >= START[m]:
            out.append(SIGN[m])
        else:
            out.append(SIGN[m - 1] if m > 1 else SIGN[12])
    print("\n".join(out))

main()