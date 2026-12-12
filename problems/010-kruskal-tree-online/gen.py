import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
M = random.randint(0, 12)
Q = random.randint(1, 8)
W = random.choice([5, 10**9])
X = [random.randint(1, random.choice([3, 10**9])) for _ in range(N)]
E = [(random.randint(1, N), random.randint(1, N), random.randint(1, W)) for _ in range(M)]
print(N, M, Q)
print(*X)
for e in E:
    print(*e)
# 実際に聞きたい (v, lim) を決めてから、直前の答えを使ってエンコードする
last = 0
for _ in range(Q):
    v = random.randrange(N)
    lim = random.randint(1, min(W + 1, 10**9))
    print((v - last) % N, (lim - 1 - last) % 10**9)
    G = [[] for _ in range(N)]
    for x, y, w in E:
        if w <= lim:
            G[x - 1].append(y - 1)
            G[y - 1].append(x - 1)
    seen = {v}
    st = [v]
    while st:
        x = st.pop()
        for y in G[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    last = sum(X[x] for x in seen)
