from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

t = int(input().strip())
for _ in range(t):
    n = int(input().strip())
    data = list(map(int, input().split()))
    data.sort()
    cnt = 0
    
    for i in range(0, n - 2):
        if data[i] > 0:
            break
        l = i + 1
        r = len(data) - 1
        while l < r:
            sum = data[i] + data[l] + data[r]
            if sum == 0:
                cnt += 1
                l += 1
                r -= 1
            elif sum < 0:
                l += 1
            else:
                r -= 1
    print(cnt)
