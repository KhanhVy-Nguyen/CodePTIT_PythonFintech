import sys

out = []
for tok in sys.stdin.read().split():
    n = int(tok)
    if n == 0:
        break
    cnt = 1
    while n != 1:
        n = n // 2 if n % 2 == 0 else n * 3 + 1
        cnt += 1
    out.append(str(cnt))

print("\n".join(out))