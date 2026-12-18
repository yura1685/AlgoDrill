import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 6)
M = random.randint(1, 11)
K = random.randint(1, 5)
print(N, M)
for _ in range(M):
    a = random.randint(1, N - 1)
    b = random.randint(a + 1, N)
    print(a, b, random.randint(1, min(K, M)))
