N, M = map(int, input().split())
rev = [[] for _ in range(N)]
out_deg = [0] * N
for _ in range(M):
    u, v = map(int, input().split())
    rev[v - 1].append(u - 1)
    out_deg[u - 1] += 1

# 後退解析：結果の確定した頂点から、逆向きの辺をたどって確定させていく
res = ['D'] * N
remain = out_deg[:]  # まだ「相手の勝ち」と確定していない行き先の数
queue = [v for v in range(N) if out_deg[v] == 0]
for v in queue:
    res[v] = 'L'
for v in queue:
    for u in rev[v]:
        if res[u] != 'D':
            continue
        if res[v] == 'L':
            # 相手の負けの頂点へ動ける -> 勝ち
            res[u] = 'W'
            queue.append(u)
        else:
            remain[u] -= 1
            if remain[u] == 0:
                # どこへ動いても相手の勝ち -> 負け
                res[u] = 'L'
                queue.append(u)
print(''.join(res))
