import sys

def main():
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    wishes = set()
    for i in range(1, n + 1):
        s = lines[i].rstrip("\r") if i < len(lines) else ""
        wishes.add(s)
    print(len(wishes))

main()