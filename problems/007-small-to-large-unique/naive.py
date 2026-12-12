from collections import Counter
N = int(input())
C = list(map(int, input().split()))
P = [0, 0] + list(map(int, input().split()))
for v in range(1, N + 1):
    cnt = Counter()
    for u in range(1, N + 1):
        w = u
        while w and w != v:
            w = P[w]
        if w == v:
            cnt[C[u - 1]] += 1
    print(sum(1 for k in cnt.values() if k == 1))
