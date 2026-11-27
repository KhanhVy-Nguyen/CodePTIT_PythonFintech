from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

'''
Cho số nguyên dương N không quá 6 chữ số.

Hãy liệt kê các số nhỏ hơn N thỏa mãn cả ba điều kiện:

N là số thuận nghịch
Tất cả các chữ số của N đều chẵn
Số chữ số của N cũng là một số chẵn
'''

even_first = ['2', '4', '6', '8']
even_all = ['0', '2', '4', '6', '8']
lst = []

for a in even_first:
    s = a + a
    lst.append(int(s))

for a in even_first:
    for b in even_all:
        s = a + b
        lst.append(int(s + s[::-1]))

for a in even_first:
    for b in even_all:
        for c in even_all:
            s = a + b + c
            lst.append(int(s + s[::-1]))



t = int(input().strip())
for _ in range(t):
    n = int(input().strip())
    res = []
    for x in lst:
        if x < n:
            x = str(x)
            res.append(x)

    print(" ".join(res))

