N, Q = map(int, input().split())
I = [tuple(map(int, input().split())) for _ in range(N)]
for _ in range(Q):
    L, R = map(int, input().split())
    # 指数時間の全探索
    cand = [(l, r) for l, r in I if L <= l and r <= R]
    best = 0
    n = len(cand)
    for mask in range(1 << n):
        ch = sorted(cand[i] for i in range(n) if mask >> i & 1)
        if all(ch[i][1] <= ch[i + 1][0] for i in range(len(ch) - 1)):
            best = max(best, len(ch))
    print(best)
