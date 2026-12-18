from functools import lru_cache
N, M = map(int, input().split())
g = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u - 1].append(v - 1)


# 手番のプレイヤーが、残り d 手以内に勝ちを確定できるか / 負けが確定するか
@lru_cache(maxsize=None)
def win(v, d):
    return d > 0 and any(lose(w, d - 1) for w in g[v])


@lru_cache(maxsize=None)
def lose(v, d):
    if not g[v]:
        return True
    return d > 0 and all(win(w, d - 1) for w in g[v])


D = 2 * N + 5  # 勝敗が付くなら、この手数以内に付く
print(''.join('W' if win(v, D) else 'L' if lose(v, D) else 'D' for v in range(N)))
