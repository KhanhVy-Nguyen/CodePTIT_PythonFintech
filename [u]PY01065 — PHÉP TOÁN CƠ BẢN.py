import sys

def match(pat, x):
    s = str(x)
    return len(s) == 2 and all(p == '?' or p == d for p, d in zip(pat, s))

def solve(line):
    s = line.replace(' ', '')
    A, op, B, C = s[0:2], s[2], s[3:5], s[6:8]
    As = [a for a in range(10, 100) if match(A, a)]
    Bs = [b for b in range(10, 100) if match(B, b)]
    for o in ('+-*/' if op == '?' else op):
        for a in As:
            for b in Bs:
                if o == '+': c = a + b
                elif o == '-': c = a - b
                elif o == '*': c = a * b
                elif a % b == 0: c = a // b
                else: continue
                if match(C, c):
                    return f"{a} {o} {b} = {c}"
    return "WRONG PROBLEM!"

lines = [l.strip() for l in sys.stdin if l.strip()]
t = int(lines[0])
for line in lines[1:t + 1]:
    print(solve(line))