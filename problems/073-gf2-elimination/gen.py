import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 8)
M = random.randint(1, 10)
sw = [sorted(random.sample(range(1, N + 1), random.randint(1, N))) for _ in range(M)]
st = [1] * (N + 1)
if random.random() < 0.7:  # 解があるように作る
    for j in range(M):
        if random.random() < 0.5:
            for i in sw[j]:
                st[i] ^= 1
    S = ''.join(map(str, st[1:]))
else:
    S = ''.join(random.choice('01') for _ in range(N))
print(N, M)
print(S)
for c in sw:
    print(len(c), *c)
