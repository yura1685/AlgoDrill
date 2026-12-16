from math import gcd

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
area2 = 0
B = 0
for i in range(N):
    x1, y1 = P[i]
    x2, y2 = P[(i + 1) % N]
    area2 += x1 * y2 - x2 * y1
    B += gcd(abs(x2 - x1), abs(y2 - y1))
area2 = abs(area2)
I = (area2 - B + 2) // 2
print(I, B)
