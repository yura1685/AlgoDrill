import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 12)
Q = random.randint(1, 15)
X = random.choice([4, 20, 100])
print(N, Q)
print(*[random.randint(0, X) for _ in range(N)])
for j in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N)
    t = random.choice([1, 1, 2, 3]) if j < Q - 1 else random.choice([2, 3])
    if t == 1:
        print(1, l, r, random.randint(0, X))
    else:
        print(t, l, r)
