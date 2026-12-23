from heapq import heapify, heappush, heappop

N, M, K = map(int, input().split())
adj = [[] for _ in range(N)]
for _ in range(M):
    u, v, w = map(int, input().split())
    adj[u - 1].append((v - 1, w))
    adj[v - 1].append((u - 1, w))

INF = 1 << 60
F = K - 1  # 拠点 K を根に固定し、集合には拠点 1, ..., K-1 だけを入れる
dp = [None] * (1 << F)
for S in range(1, 1 << F):
    d = [INF] * N
    low = S & -S
    if S == low:
        d[low.bit_length() - 1] = 0
    # v で 2 つの木を合わせる（T は S の一番下の要素を含むものだけを調べる）
    T = (S - 1) & S
    while T:
        if T & low:
            a, b = dp[T], dp[S ^ T]
            for v in range(N):
                t = a[v] + b[v]
                if t < d[v]:
                    d[v] = t
        T = (T - 1) & S
    # 道を伸ばす（すべての町を始点とするダイクストラ法）
    heap = [(d[v], v) for v in range(N) if d[v] < INF]
    heapify(heap)
    while heap:
        c, v = heappop(heap)
        if c > d[v]:
            continue
        for u, w in adj[v]:
            if c + w < d[u]:
                d[u] = c + w
                heappush(heap, (c + w, u))
    dp[S] = d
print(dp[-1][K - 1])
