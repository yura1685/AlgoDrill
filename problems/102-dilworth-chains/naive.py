N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]


def le(a, b):
    return a[0] <= b[0] and a[1] <= b[1]


# chain[mask] : mask のコインを 1 台で拾えるか（どの 2 枚も比較可能か）
full = 1 << N
chain = [True] * full
for mask in range(full):
    idx = [i for i in range(N) if mask >> i & 1]
    chain[mask] = all(le(P[a], P[b]) or le(P[b], P[a]) for a in idx for b in idx)
INF = 10**9
dp = [INF] * full
dp[0] = 0
for mask in range(1, full):
    low = mask & -mask
    sub = mask
    while sub:
        if sub & low and chain[sub]:
            dp[mask] = min(dp[mask], dp[mask ^ sub] + 1)
        sub = (sub - 1) & mask
print(dp[full - 1])
