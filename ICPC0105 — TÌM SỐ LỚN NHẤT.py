from math import *
import re
from sys import stdin

#===NNKhanhVyB25DCTC140===


t = int(input().strip())
for _ in range(t):
    s = input().strip()
    res = max(list(map(int, re.findall(r'\d+', s))))
    print(res)
