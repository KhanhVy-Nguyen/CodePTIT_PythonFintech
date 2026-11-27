import sys

data = sys.stdin.read().split()
t, p = int(data[0]), 1
for _ in range(t):
    b, s = int(data[p]), data[p + 1]; p += 2
    k = b.bit_length() - 1                  # 2→1, 4→2, 8→3, 16→4
    s = '0' * (-len(s) % k) + s             # thêm 0 bên trái cho đủ bội k
    print(''.join('0123456789ABCDEF'[int(s[i:i + k], 2)]
                  for i in range(0, len(s), k)))