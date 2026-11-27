from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

s = "123.456.789"
parts = s.split(".")
for x in parts:
    print(type(x))
print(len(parts))