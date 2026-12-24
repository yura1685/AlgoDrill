N, Q = map(int, input().split())
A = list(map(int, input().split()))

size = 1
while size < N:
    size *= 2
# fab[v] : ノード v の区間での最大値
# a = 0 なら左端の日は働けない、b = 0 なら右端の日は働けない（1 なら働いても働かなくてもよい）
f00 = [0] * (2 * size)
f01 = [0] * (2 * size)
f10 = [0] * (2 * size)
f11 = [0] * (2 * size)


def pull(v):
    # 境目の 2 日のうち、左の区間の右端を休むか、右の区間の左端を休む
    l, r = 2 * v, 2 * v + 1
    f00[v] = max(f00[l] + f10[r], f01[l] + f00[r])
    f01[v] = max(f00[l] + f11[r], f01[l] + f01[r])
    f10[v] = max(f10[l] + f10[r], f11[l] + f00[r])
    f11[v] = max(f10[l] + f11[r], f11[l] + f01[r])


for i in range(N):
    f11[size + i] = max(0, A[i])
for v in range(size - 1, 0, -1):
    pull(v)

ans = []
for _ in range(Q):
    p, x = map(int, input().split())
    v = size + p - 1
    f11[v] = max(0, x)
    v //= 2
    while v:
        pull(v)
        v //= 2
    ans.append(f11[1])
print(*ans, sep='\n')
