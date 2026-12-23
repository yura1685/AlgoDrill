N = int(input())
jobs = [tuple(map(int, input().split())) for _ in range(N)]
best, cnt = -1, 0
for mask in range(1 << N):
    chosen = sorted(jobs[i] for i in range(N) if mask >> i & 1)
    if any(chosen[i][1] > chosen[i + 1][0] for i in range(len(chosen) - 1)):
        continue
    total = sum(w for s, t, w in chosen)
    if total > best:
        best, cnt = total, 1
    elif total == best:
        cnt += 1
print(best, cnt % 998244353)
