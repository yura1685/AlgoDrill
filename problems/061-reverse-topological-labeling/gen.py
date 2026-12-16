import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(2, 7)
M = random.randint(1, 8)
order = list(range(1, N + 1))
random.shuffle(order)
pos = {v: i for i, v in enumerate(order)}
print(N, M)
for _ in range(M):
    a, b = random.sample(range(1, N + 1), 2)
    if random.random() < 0.9 and pos[a] > pos[b]:
        a, b = b, a  # ほとんどの場合は矛盾しないように
    print(a, b)
