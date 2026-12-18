# 局面（数の多重集合）を状態にしてゲームを全探索する
from functools import lru_cache

N = int(input())
A = tuple(sorted(map(int, input().split())))


def moves(state):
    res = []
    for i, x in enumerate(state):
        for d in range(1, x):
            if x % d == 0:
                res.append(tuple(sorted(state[:i] + (d,) + state[i + 1:])))
    return res


@lru_cache(maxsize=None)
def win(state):
    return any(not win(t) for t in moves(state))


print(sum(1 for t in moves(A) if not win(t)))
