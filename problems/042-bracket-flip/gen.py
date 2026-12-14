import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 16)
Q = random.randint(1, 20)
print(N, Q)
print(''.join(random.choice('()') for _ in range(N)))
qs = []
for _ in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N)
    if random.random() < 0.5 and (r - l) % 2 == 0 and r < N:
        r += 1  # 偶数長を多めに
    qs.append((random.randint(1, 2), l, r))
qs[-1] = (2,) + qs[-1][1:]
for q in qs:
    print(*q)
