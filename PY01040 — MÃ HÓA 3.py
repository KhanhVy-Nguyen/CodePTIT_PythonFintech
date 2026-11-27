from math import *
from re import *
from sys import stdin

#===NNKhanhVyB25DCTC140===

'''
Cho một xâu ký tự. Quá trình mã hóa D - R - M sẽ trải qua ba bước Chia (Divide), Xoay (Rotate) và Trộn (Merge). Ví dụ với xâu: EWPGAJRB  quá trình này sẽ diễn ra như sau:

Devide: Xâu ban đầu được chia thành 2 nửa: “EWPG” và “AJRB”.
Rotate: Với mỗi nửa, tính toán giá trị xoay của nó bằng cách tính tổng giá trị các ký tự. (A = 0; B = 1; … Z = 25).  Giá trị xoay của “EWPG” là 4 + 22 + 15 + 6 = 47. Tiến hành xoay xâu  “EWPG”  đi 47 ký tự (tính cả bước chuyển từ Z về A nếu cần) ta sẽ được xâu: “ZRKB”. Tương tự, “AJRB” được chuyển thành “BKSC”
Merge: Trong bước này, mỗi ký tự trong xâu thứ nhất sẽ được xoay theo giá trị của ký tự ở vị trí tương ứng trong xâu thứ 2. Trong ví dụ trên, chữ Z trong xâu thứ nhất sẽ xoay theo giá trị B, tức là 1 vị trí. Do đó sẽ chuyển thành chữ A. Tiếp tục thực hiện với các ký tự tiếp theo ta sẽ có kết quả là “ABCD”.
Cho một xâu ký tự chỉ bao gồm các chữ cái in hoa với số lượng ký tự là chẵn, bạn hãy tìm xâu mã hóa DRM tương ứng.
'''

t = int(input().strip())
for _ in range(t):
    s = input().strip()

    mid = len(s) // 2

    s1 = s[ : mid]
    s2 = s[mid : ]

    tt1 = 0
    tt2 = 0
    for i in range(mid):
        tt1 += ord(s1[i]) - ord('A')
        tt2 += ord(s2[i]) - ord('A')

    tt1 = tt1 % 26
    tt2 = tt2 % 26

    res = ""
    for i in range(mid):
        val1 = (ord(s1[i]) - ord('A') + tt1) % 26
        val2 = (ord(s2[i]) - ord('A') + tt2) % 26
        val = (val1 + val2) % 26
        ch = chr(val + ord('A'))
        res += ch
    print(res)







