import sys, re

data = sys.stdin.read().split()
t = int(data[0])
for s in data[1:t + 1]:
    print(max(map(int, re.findall(r'\d+', s))))