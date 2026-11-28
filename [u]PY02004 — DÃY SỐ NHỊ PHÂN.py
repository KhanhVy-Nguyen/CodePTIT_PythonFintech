import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = data[1:1 + n]
    print(sum(1 for i in range(n - 1) if a[i] != a[i + 1]))

main()