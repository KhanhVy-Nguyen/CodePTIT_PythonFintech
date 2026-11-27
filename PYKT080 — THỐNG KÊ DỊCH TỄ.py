from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

n, m = map(int, input().split())
matrix = []

for i in range(1, n + 1):
    row = list(map(int, input().split()))
    matrix.append(row)
        
