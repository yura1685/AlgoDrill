import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 4)
print(N)
x = random.randint(0, 10**4)
for _ in range(N):
    M = random.randint(1, 12)
    A = random.randrange(M)
    # 半分くらいは解が存在するように作る
    B = A * x % M if random.random() < 0.7 else random.randrange(M)
    print(A, B, M)
