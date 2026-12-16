import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 15)
Q = random.randint(1, 15)
X = random.choice([5, 30, 10**9])
A = [random.randint(0, X) for _ in range(N)]
print(N, Q)
print(*A)
last = 0
for _ in range(Q):
    l = random.randint(1, N)
    r = random.randint(l, N)
    a = random.randint(0, X)
    b = random.randint(a, X)
    print(l ^ last, r ^ last, a ^ last, b ^ last)
    last = sum(1 for i in range(l - 1, r) if a <= A[i] <= b)
