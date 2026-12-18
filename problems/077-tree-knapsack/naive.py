MOD = 998244353
N = int(input())
adj = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    adj[u - 1].append(v - 1)
    adj[v - 1].append(u - 1)
ans = [0] * (N + 1)
for S in range(1, 1 << N):
    s = (S & -S).bit_length() - 1
    seen = 1 << s
    st = [s]
    while st:
        v = st.pop()
        for w in adj[v]:
            if S >> w & 1 and not seen >> w & 1:
                seen |= 1 << w
                st.append(w)
    if seen == S:
        ans[bin(S).count('1')] += 1
print(*[x % MOD for x in ans[1:]])
