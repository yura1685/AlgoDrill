N, K, D = map(int, input().split())
last = []  # last[g] : 班 g の最後の人の番号


def count(i):
    if i > N:
        return 1 if len(last) == K else 0
    res = 0
    for g in range(len(last)):
        if i - last[g] > D:
            old, last[g] = last[g], i
            res += count(i + 1)
            last[g] = old
    if len(last) < K:
        last.append(i)
        res += count(i + 1)
        last.pop()
    return res


print(count(1) % 998244353)
