import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 9)
M = random.randint(1, 3 * N)
print(N, M)
for _ in range(M):
    if random.random() < 0.6:
        # 番号の小さい方から大きい方への辺を多めにして、深い構造を作る
        u = random.randint(1, N - 1)
        v = random.randint(u + 1, min(N, u + 2))
    else:
        u = random.randint(1, N)
        v = random.randint(1, N)
    print(u, v)
