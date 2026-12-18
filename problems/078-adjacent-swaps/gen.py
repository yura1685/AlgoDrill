import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 7)
C = random.randint(1, 4)
A = [random.randint(1, C) for _ in range(N)]
B = A[:]
random.shuffle(B)
if random.random() < 0.2:
    B[random.randrange(N)] = random.randint(1, C + 1)
print(N)
print(*A)
print(*B)
