from math import isqrt

P, A, Q = map(int, input().split())
B = [int(input()) for _ in range(Q)]

# baby-step の個数 m を √(PQ) 程度にすると、
# 前計算 O(m) と各クエリ O(P / m) の合計 O(m + QP/m) が最小になる
m = min(P, isqrt(P * Q) + 1)

# table[A^j mod P] = j（0 <= j < m、同じ値が再び出たら位数に達したので打ち切る）
table = {}
cur = 1
for j in range(m):
    if cur in table:
        break
    table[cur] = j
    cur = cur * A % P

# giant-step: B * (A^{-m})^i が table にあれば x = i*m + j
inv_am = pow(pow(A, m, P), P - 2, P)
steps = (P - 1) // m + 1
out = []
for b in B:
    cur = b
    ans = -1
    for i in range(steps):
        j = table.get(cur)
        if j is not None:
            ans = i * m + j
            break
        cur = cur * inv_am % P
    out.append(ans)
print('\n'.join(map(str, out)))
