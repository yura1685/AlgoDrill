import random

N = int(input())
A = list(map(int, input().split()))
h = {}
cnt = {0: 1}
cur = 0
for a in A:
    if a not in h:
        h[a] = random.getrandbits(64)
    cur ^= h[a]
    cnt[cur] = cnt.get(cur, 0) + 1
print(sum(c * (c - 1) // 2 for c in cnt.values()))
