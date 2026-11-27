from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

def isIP(s):
    s = str(s)
    lst = s.split(".")
    if len(lst) != 4:
        return False
    for x in lst:
        if len(x) > 1 and x[0] == '0':
            return False

        if not x.isdigit():
            return False
        
        x = int(x)
        if x < 0 or x > 255:
            return False
        
    return True

t = int(input().strip())
for _ in range(t):
    s = input().strip()
    if isIP(s):
        print("YES")
    else:
        print("NO")