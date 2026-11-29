n, x = map(int, input().split())

# Sàng Eratosthenes: số nguyên tố thứ 1000 là 7919, nên sàng đến 8000 là đủ
LIMIT = 8000
is_prime = [True] * (LIMIT + 1)
is_prime[0] = is_prime[1] = False
for i in range(2, int(LIMIT ** 0.5) + 1):
    if is_prime[i]:
        for j in range(i * i, LIMIT + 1, i):
            is_prime[j] = False

primes = [i for i in range(LIMIT + 1) if is_prime[i]][:n]

res = [x]
for p in primes:
    x += p
    res.append(x)

print(*res)