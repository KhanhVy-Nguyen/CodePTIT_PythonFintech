import sys

data = sys.stdin.read().split()
idx = 0
t = int(data[idx]); idx += 1

for _ in range(t):
    n = int(data[idx]); idx += 1
    a = sorted(map(int, data[idx:idx + n])); idx += n
    b = sorted(map(int, data[idx:idx + n])); idx += n

    if all(a[i] <= b[i] for i in range(n)):
        print("YES")
    else:
        print("NO")