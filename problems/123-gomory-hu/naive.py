N, M, Q = map(int, input().split())
E = [tuple(map(int, input().split())) for _ in range(M)]
# 頂点を 2 つに分ける方法をすべて試して、カットの容量を求める
cut = []
for S in range(1 << N):
    cut.append(sum(c for u, v, c in E if (S >> (u - 1) & 1) != (S >> (v - 1) & 1)))
for _ in range(Q):
    s, t = map(int, input().split())
    print(min(cut[S] for S in range(1 << N) if S >> (s - 1) & 1 and not S >> (t - 1) & 1))
