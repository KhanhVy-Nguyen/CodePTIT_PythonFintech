from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

'''
Một số nguyên dương được gọi là số tăng giảm nếu thỏa mãn các điều kiện:

Có từ 3 chữ số trở lên
Tìm ra một vị trí trong dãy chữ số sao cho từ bên trái đến vị trí đó thỏa mãn thứ tự tăng dần (tăng chặt) còn từ vị trí đó đến hết thì thỏa mãn thứ tự giảm dần (giảm chặt).
Viết chương trình kiểm tra một số có phải số tăng giảm hay không.
'''

def isOk(n):
    s = str(n)
    if len(s) < 3:
        return False
    
    pos = s.index(max(s))
    if pos == 0 or pos == len(s) - 1:
        return False
    
    for i in range(1, pos + 1):
        if int(s[i]) <= int(s[i - 1]):
            return False
    for i in range(pos, len(s) - 1):
        if int(s[i + 1]) >= int(s[i]):
            return False
    return True


t = int(input().strip())
for _ in range(t):
    s = input().strip()
    if isOk(s):
        print("YES")
    else:
        print("NO")

