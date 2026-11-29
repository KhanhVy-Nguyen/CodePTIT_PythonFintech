import sys

data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:n + 1]))

chan = iter(sorted(x for x in a if x % 2 == 0))
le = iter(sorted((x for x in a if x % 2 == 1), reverse=True))

res = [next(chan) if x % 2 == 0 else next(le) for x in a]
print(*res)