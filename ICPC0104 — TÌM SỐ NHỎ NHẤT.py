from math import *
import re
from sys import stdin

#===NNKhanhVyB25DCTC140===


t = int(input().strip())
for _ in range(t):
    s = input().strip()
    res = min(list(map(int, re.findall(r'\d+', s))))
    print(res)




# import sys, re

# data = sys.stdin.read().split()
# t = int(data[0])
# for s in data[1:t + 1]:
#     print(min(map(int, re.findall(r'\d+', s))))