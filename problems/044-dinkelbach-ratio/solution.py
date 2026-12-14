from math import gcd

N, K = map(int, input().split())
AB = [tuple(map(int, input().split())) for _ in range(N)]

p, q = 0, 1  # 現在のコスパ x = p / q
while True:
    # A_i - x B_i（を q 倍したもの）の大きい順に K 個
    S = sorted(AB, key=lambda ab: q * ab[0] - p * ab[1], reverse=True)[:K]
    sa = sum(a for a, _ in S)
    sb = sum(b for _, b in S)
    if q * sa - p * sb == 0:  # F(x) = 0
        break
    p, q = sa, sb
g = gcd(p, q)
print(f'{p // g}/{q // g}')
