import sys

data = list(map(int, sys.stdin.read().split()))
n, a = data[0], data[1:]
st = []
for x in a[:n]:
    if st and (st[-1] + x) % 2 == 0:
        st.pop()
    else:
        st.append(x)
print(len(st))