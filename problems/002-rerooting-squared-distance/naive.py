MOD = 998244353
N = int(input())
W = list(map(int, input().split()))
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v, c = map(int, input().split())
    G[u - 1].append((v - 1, c))
    G[v - 1].append((u - 1, c))
for s in range(N):
    d = [-1] * N
    d[s] = 0
    st = [s]
    while st:
        v = st.pop()
        for u, c in G[v]:
            if d[u] < 0:
                d[u] = d[v] + c
                st.append(u)
    print(sum(W[u] * d[u] ** 2 for u in range(N)) % MOD)
