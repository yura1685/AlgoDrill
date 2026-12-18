from itertools import permutations

N = int(input())
p = list(map(int, input().split()))
cnt = 0
for perm in permutations(range(1, N + 1)):
    pos = {v: i for i, v in enumerate(perm)}
    if all(p[i - 1] == 0 or pos[p[i - 1]] < pos[i] for i in range(1, N + 1)):
        cnt += 1
print(cnt % 998244353)
