import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
T = random.choice([4, 8, 15])
W = random.choice([1, 3, 10])
print(N)
for _ in range(N):
    s, t = sorted(random.sample(range(T + 1), 2))
    print(s, t, random.randint(1, W))
