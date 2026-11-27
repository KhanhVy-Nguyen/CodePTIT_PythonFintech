from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

'''
Xâu ký tự S được tạo ra bằng cách bổ sung dần các ký tự chữ cái Tiếng Anh in hoa như sau.

Bước 1: Chỉ có chữ cái A
Bước 2: Thêm chữ cái B vào giữa 2 chữ A => S = "ABA"
Bước 3: Thêm chữ cái C vào giữa 2 xâu đã có ở bước 2: S = "ABACABA"
Cứ như vậy cho đến bước thứ N (0 < N < 26)

Hãy xác định ký tự thứ K trong bước biến đổi thứ N là chữ cái gì?
'''
def what(n):
    n = int(n)
    first = ['A']
    for i in range(1, n + 1):
        ch = ord
    



t = int(input())
for _ in range(t):
    n, k = map(int(input().strip()))
    k -= 1
    n -= 1
    s = what(n)
    print(s[k])