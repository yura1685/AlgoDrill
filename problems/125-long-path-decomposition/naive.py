N = int(input())
P = [0, 0] + list(map(int, input().split()))
W = [0] + list(map(int, input().split()))
S = [[0] * N for _ in range(N + 1)]
for i in range(1, N + 1):
    v, d = i, 0
    while v:
        S[v][d] += W[i]
        v = P[v]
        d += 1
for v in range(1, N + 1):
    print(S[v].index(max(S[v])))
