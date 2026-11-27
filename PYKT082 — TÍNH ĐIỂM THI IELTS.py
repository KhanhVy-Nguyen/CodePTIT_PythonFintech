from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

def rang(n):
    n = float(n)
    band = 0
    if n >= 39 and n <= 40:
        band = 9.0
    elif n >= 37 and n <= 38:
        band = 8.5
    elif n >= 35 and n <= 36:
        band = 8.0
    elif n >= 33 and n <= 34:
        band = 7.5
    elif n >= 30 and n <= 32:
        band = 7.0
    elif n >= 27 and n <= 29:
        band = 6.5
    elif n >= 23 and n <= 26:
        band = 6.0
    elif n >= 20 and n <= 22:
        band = 5.5
    elif n >= 16 and n <= 19:
        band = 5.0
    elif n >= 13 and n <= 15:
        band = 4.5
    elif n >= 10 and n <= 12:
        band = 4.0
    elif n >= 7 and n <= 9:
        band = 3.5
    elif n >= 5 and n <= 6:
        band = 3.0
    elif n >= 3 and n <= 4:
        band = 2.5
    return band

def aver(a, b, c, d):
    m = rang(a)
    n = rang(b)

    ave1 = (m + n + c + d) / 4 
    ave2 = int(ave1)
    rem = ave1 - ave2
    res = 0
    if rem < 0.25:
        res = float(ave2)
    elif rem < 0.75:
        res = ave2 + 0.5
    else:
        res = ave2 + 1.0

    return float(res)


t = int(input().strip())
for _ in range(t):
    a, b, c, d = map(float, input().split())

    res = aver(a, b, c, d)

    print(res)