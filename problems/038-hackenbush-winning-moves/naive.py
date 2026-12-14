# 残っている節点の集合を状態としてゲームを全探索する
from functools import lru_cache

N = int(input())
P = [p - 1 for p in map(int, input().split())]
desc = [1 << v for v in range(N)]  # 各節点の子孫（自分を含む）の集合
for v in range(N - 1, -1, -1):
    if P[v] >= 0:
        desc[P[v]] |= desc[v]


def moves(S):
    # 枝 (P[v], v) を切る = v の子孫をすべて消す
    return [S & ~desc[v] for v in range(N) if S >> v & 1 and P[v] >= 0]


@lru_cache(maxsize=None)
def win(S):
    return any(not win(T) for T in moves(S))


print(sum(1 for T in moves((1 << N) - 1) if not win(T)))
