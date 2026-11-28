import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    if len(data) >= 2 and data[0].isdigit() and int(data[0]) == len(data) - 1:
        data = data[1:]
    out = ["YES" if s[0] == s[-1] else "NO" for s in data]
    print("\n".join(out))

main()