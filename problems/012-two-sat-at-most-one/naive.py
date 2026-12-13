from itertools import product

N, D, M = map(int, input().split())
C = [tuple(map(int, input().split())) for _ in range(N)]
R = [tuple(map(int, input().split())) for _ in range(M)]
ok = False
for ch in product((0, 1), repeat=N):
    days = [C[i][ch[i]] for i in range(N)]
    if len(set(days)) < N:
        continue
    if any(ch[x - 1] == p - 1 and ch[y - 1] == q - 1 for x, p, y, q in R):
        continue
    ok = True
    break
print('Yes' if ok else 'No')
