import sys

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    if n % 3 == 0:
        return n == 3
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def perfect_prime(s):
    # mỗi chữ số phải là số nguyên tố
    if any(c not in "2357" for c in s):
        return False
    if not is_prime(sum(int(c) for c in s)):
        return False
    return is_prime(int(s)) and is_prime(int(s[::-1]))

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        out.append("Yes" if perfect_prime(data[k]) else "No")
    print("\n".join(out))

main()
