from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

'''
Hệ cơ số 3 chỉ biểu diễn các số sử dụng ba chữ số là 0, 1, 2.

Nhập vào dãy biểu diễn không quá 18 ký tự, hãy kiểm tra xem dãy biểu diễn nào là đúng với hệ cơ số 3.
'''


t = int(input().strip())
for _ in range(t):
    s = input().strip()

    if set(s) <= {'0', '1', '2'}:
        print("YES")
    else:
        print("NO")