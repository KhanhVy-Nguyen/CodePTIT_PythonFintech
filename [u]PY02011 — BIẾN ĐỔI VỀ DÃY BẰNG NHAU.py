import sys

data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:n + 1]))

best_cost = None
best_val = None
for v in a:
    cost = sum(abs(x - v) for x in a)
    if best_cost is None or cost < best_cost:
        best_cost = cost
        best_val = v

print(best_cost, best_val)