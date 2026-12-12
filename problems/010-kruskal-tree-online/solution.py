N, M, Q = map(int, input().split())
X = list(map(int, input().split()))
E = []
for _ in range(M):
    u, v, w = map(int, input().split())
    E.append((w, u - 1, v - 1))
E.sort()

# クラスカル再構築木: 葉 0..N-1 は元の頂点、内部ノードは辺の併合を表す
size = 2 * N
par = list(range(size))      # 再構築木の親（根は自分自身）
wt = [0] * size              # 内部ノードの重み（併合した辺の重み）
val = X + [0] * N            # 部分木内の X の総和
uf = list(range(size))


def find(x):
    r = x
    while uf[r] != r:
        r = uf[r]
    while uf[x] != r:
        uf[x], x = r, uf[x]
    return r


nxt = N
for w, u, v in E:
    a, b = find(u), find(v)
    if a == b:
        continue
    par[a] = par[b] = nxt
    uf[a] = uf[b] = nxt
    wt[nxt] = w
    val[nxt] = val[a] + val[b]
    nxt += 1

# ダブリング: up[k][x] は x から 2^k 回親をたどったノード
up = [par[:nxt]]
for _ in range(max(1, nxt.bit_length())):
    p = up[-1]
    up.append([p[y] for y in p])
LOG = len(up)

out = []
last = 0
rup = up[::-1]
for _ in range(Q):
    a, b = map(int, input().split())
    v = (a + last) % N
    lim = (b + last) % 10**9 + 1
    # 重みが lim 以下の祖先のうち、最も上のものまで登る
    # （根の親は根自身で、重みは祖先ほど大きいので、この判定で正しく登れる）
    x = v
    for u in rup:
        y = u[x]
        if wt[y] <= lim:
            x = y
    last = val[x]
    out.append(last)
print('\n'.join(map(str, out)))
