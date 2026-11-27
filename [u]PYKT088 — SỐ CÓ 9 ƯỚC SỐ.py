from math import *
from re import *
from bisect import bisect_right

#===NNKhanhVyB25DCTC140===


n = int(input())
m = isqrt(n)

# Sàng Eratosthenes đến m
is_p = [True] * (m + 1)
is_p[0:2] = [False, False][:m + 1]
for i in range(2, isqrt(m) + 1):
    if is_p[i]:
        is_p[i*i::i] = [False] * len(is_p[i*i::i])
primes = [i for i in range(m + 1) if is_p[i]]

ans = 0
for i, p in enumerate(primes):
    # Dạng p^8
    if p ** 8 <= n:
        ans += 1
    # Dạng p^2 * q^2 với q > p và p*q <= m
    if p * p >= m:
        break
    ans += max(0, bisect_right(primes, m // p) - (i + 1))

print(ans)