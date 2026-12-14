import random

S = input()
T = input()
MOD = (1 << 61) - 1
B = random.randrange(10**6, MOD - 1)  # 基数は実行ごとにランダムに選ぶ


def prefix_hash(s):
    h = [0] * (len(s) + 1)
    for i, c in enumerate(s):
        h[i + 1] = (h[i] * B + ord(c)) % MOD
    return h


hs = prefix_hash(S)
ht = prefix_hash(T)


def windows(h, n, L):
    """長さ L のすべての部分文字列のハッシュ: h[i+L] - h[i] * B^L"""
    bl = pow(B, L, MOD)
    return [(h[i + L] - h[i] * bl) % MOD for i in range(n - L + 1)]


def common(L):
    """S と T に長さ L の共通部分文字列があるか"""
    if L == 0:
        return True
    st = set(windows(hs, len(S), L))
    return any(x in st for x in windows(ht, len(T), L))


# 長さ L の共通部分文字列があれば、長さ L - 1 のものもある（単調性）→ 二分探索
lo, hi = 0, min(len(S), len(T)) + 1
while hi - lo > 1:
    mid = (lo + hi) // 2
    if common(mid):
        lo = mid
    else:
        hi = mid
print(lo)
