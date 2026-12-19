import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 30)
K = random.randint(1, min(N, random.choice([3, N])))  # 1 ≤ K ≤ N
shape = random.choice(['random', 'path', 'star', 'caterpillar'])
lab = list(range(1, N + 1))
random.shuffle(lab)
print(N, K)
for v in range(2, N + 1):
    if shape == 'random':
        p = random.randint(1, v - 1)
    elif shape == 'path':
        p = v - 1
    elif shape == 'star':
        p = 1
    else:
        p = random.randint(max(1, v - 2), v - 1)
    print(lab[p - 1], lab[v - 1])
