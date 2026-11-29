import sys

data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:n + 1]))

LIMIT = 10100  # số nguyên tố ngay sau 10000 là 10007
is_prime = [True] * (LIMIT + 1)
is_prime[0] = is_prime[1] = False
for i in range(2, int(LIMIT ** 0.5) + 1):
    if is_prime[i]:
        for j in range(i * i, LIMIT + 1, i):
            is_prime[j] = False

def dist(x):
    d = 0
    while True:
        if (x - d >= 2 and is_prime[x - d]) or is_prime[x + d]:
            return d
        d += 1

print(max(dist(x) for x in a))