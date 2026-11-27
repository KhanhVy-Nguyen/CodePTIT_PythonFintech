def solve(n):
    while n % 2 == 0:       # bỏ hết thừa số 2
        n //= 2
    cnt, p = 1, 3           # đếm số ước của phần lẻ
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        cnt *= e + 1
        p += 2
    if n > 1:
        cnt *= 2
    return cnt - 1

for _ in range(int(input())):
    print(solve(int(input())))