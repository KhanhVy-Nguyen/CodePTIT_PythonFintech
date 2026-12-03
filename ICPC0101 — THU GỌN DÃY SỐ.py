from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

n = int(input().strip())
a = map(int, input().split())
st = []
for x in a:
    if st and (st[-1] + x) % 2 == 0:
        st.pop()
    else:
        st.append(x)
print(len(st))



# import sys

# data = list(map(int, sys.stdin.read().split()))
# n, a = data[0], data[1:]
# st = []
# for x in a[:n]:
#     if st and (st[-1] + x) % 2 == 0:
#         st.pop()
#     else:
#         st.append(x)
# print(len(st))