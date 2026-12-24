from bisect import bisect_right

MOD = 998244353
N = int(input())
jobs = []
for _ in range(N):
    s, t, w = map(int, input().split())
    jobs.append((t, s, w))
jobs.sort()  # 終了時刻の昇順
ends = [t for t, s, w in jobs]

best = [0] * (N + 1)  # best[i] : 先頭 i 件から選ぶときの最大値
cnt = [1] * (N + 1)   # cnt[i]  : 最大値を達成する選び方の個数
for i in range(N):
    t, s, w = jobs[i]
    p = bisect_right(ends, s)  # 終了時刻が s 以下のものは先頭 p 件
    skip, take = best[i], best[p] + w
    if skip > take:
        best[i + 1], cnt[i + 1] = skip, cnt[i]
    elif skip < take:
        best[i + 1], cnt[i + 1] = take, cnt[p]
    else:
        best[i + 1], cnt[i + 1] = skip, (cnt[i] + cnt[p]) % MOD
print(best[N], cnt[N])
