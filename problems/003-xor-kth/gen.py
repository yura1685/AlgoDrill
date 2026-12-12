import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 10)
B = random.choice([2, 4, 60])
Q = random.randint(1, 10)
# 一次従属なベクトルが多く出るよう、少数のベクトルの組合せで作ることもある
if random.random() < 0.5:
    base = [random.randrange(1 << B) for _ in range(random.randint(1, 3))]
    A = []
    for _ in range(N):
        x = 0
        for b in base:
            if random.random() < 0.5:
                x ^= b
        A.append(x)
else:
    A = [random.randrange(1 << B) for _ in range(N)]
print(N, Q)
print(*A)
for _ in range(Q):
    print(random.randint(1, 1 << N))
