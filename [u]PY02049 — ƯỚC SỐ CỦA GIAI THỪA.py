import sys

data = sys.stdin.read().split()
t = int(data[0])
out = []
for i in range(t):
    n, p = int(data[2*i + 1]), int(data[2*i + 2])
    x = 0
    while n:
        n //= p
        x += n
    out.append(x)
print('\n'.join(map(str, out)))