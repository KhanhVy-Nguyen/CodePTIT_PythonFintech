import sys

data = sys.stdin.read().split()
idx = 0
out = []

while idx < len(data):
    n = int(data[idx]); idx += 1
    if n == 0:
        break
    a = [int(x) for x in data[idx:idx + n]]
    idx += n

    mn, mx = min(a), max(a)
    if mn == mx:
        out.append("BANG NHAU")
    else:
        out.append(f"{mn} {mx}")

print("\n".join(out))