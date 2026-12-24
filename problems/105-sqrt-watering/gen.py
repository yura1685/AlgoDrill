import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 20)
Q = random.randint(1, 15)
queries = []
for _ in range(Q - 1):
    if random.random() < 0.5:
        m = random.randint(1, N)
        queries.append(f'1 {m} {random.randrange(m)} {random.randint(1, 10)}')
    else:
        queries.append(f'2 {random.randint(1, N)}')
queries.append(f'2 {random.randint(1, N)}')
print(N, Q)
print('\n'.join(queries))
