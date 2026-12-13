from itertools import accumulate

N, K = map(int, input().split())
G = [[] for _ in range(N)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    G[u - 1].append(v - 1)
    G[v - 1].append(u - 1)

removed = [False] * N
par = [-1] * N
size = [0] * N


def count_pairs(depths):
    """深さの多重集合から、和が K 以下になる組 (順不同・異なる要素) の個数を数える。"""
    m = max(depths)
    cnt = [0] * (m + 1)
    for d in depths:
        cnt[d] += 1
    pre = list(accumulate(cnt))
    s = 0
    for d in range(min(m, K) + 1):
        if cnt[d]:
            s += cnt[d] * pre[min(m, K - d)]
            if 2 * d <= K:
                s -= cnt[d]  # 自分自身との組を除く
    return s // 2


def bfs(s, d0):
    """removed でない頂点だけをたどる BFS。訪れた順の頂点と深さを返す。"""
    par[s] = -1
    vs = [s]
    ds = [d0]
    i = 0
    while i < len(vs):
        v = vs[i]
        d = ds[i] + 1
        for w in G[v]:
            if w != par[v] and not removed[w]:
                par[w] = v
                vs.append(w)
                ds.append(d)
        i += 1
    return vs, ds


def calc_size(vs):
    for v in vs:
        size[v] = 1
    for v in reversed(vs[1:]):
        size[par[v]] += size[v]


ans = 0
vs, _ = bfs(0, 0)
calc_size(vs)
# todo には「成分の BFS の根と、その BFS 順」を積む（par と size は計算済み）
todo = [(0, vs)]
while todo:
    r, vs = todo.pop()
    n = len(vs)
    # 重心を探す: 根から「サイズが半分を超える子」へ降りていく
    c = r
    while True:
        for w in G[c]:
            if w != par[c] and not removed[w] and 2 * size[w] > n:
                c = w
                break
        else:
            break
    # 重心 c を通るパスを数える（同じ部分木どうしの組は引く）
    removed[c] = True
    alld = [0]
    for w in G[c]:
        if not removed[w]:
            sub, ds = bfs(w, 1)
            ans -= count_pairs(ds)
            alld += ds
            # 部分木 sub が次の成分になる。成分どうしは互いに素なので、
            # ここで計算した par と size はその成分を処理するときまで壊れない
            calc_size(sub)
            todo.append((w, sub))
    ans += count_pairs(alld)
print(ans)
