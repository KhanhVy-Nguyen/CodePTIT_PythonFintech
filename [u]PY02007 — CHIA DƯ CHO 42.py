import sys

a = list(map(int, sys.stdin.read().split()))
print(len(set(x % 42 for x in a)))