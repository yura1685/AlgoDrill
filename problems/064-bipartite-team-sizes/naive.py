N, M = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
res = ['0'] * (N + 1)
for S in range(1 << N):  # S = チーム A
    if all((S >> (u - 1) & 1) != (S >> (v - 1) & 1) for u, v in E):
        res[bin(S).count('1')] = '1'
print(''.join(res))
