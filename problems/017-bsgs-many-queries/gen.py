import random
import sys

random.seed(int(sys.argv[1]))
primes = [p for p in range(2, 300) if all(p % d for d in range(2, p))]
P = random.choice(primes)
A = random.randint(1, P - 1)
Q = random.randint(1, 10)
print(P, A, Q)
for _ in range(Q):
    print(random.randint(1, P - 1))
