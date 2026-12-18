import random
import sys

random.seed(int(sys.argv[1]))


def rand_tree(n):
    mode = random.random()
    edges = []
    for v in range(2, n + 1):
        if mode < 0.3:
            p = v - 1  # パスに近い
        elif mode < 0.5:
            p = random.randint(max(1, v - 2), v - 1)
        else:
            p = random.randint(1, v - 1)
        edges.append((p, v))
    return edges


T = random.randint(1, 3)
print(T)
for _ in range(T):
    N = random.randint(1, 7)
    A = rand_tree(N)
    if random.random() < 0.5:
        # A の頂点番号を付け替えたもの
        perm = list(range(1, N + 1))
        random.shuffle(perm)
        B = [(perm[a - 1], perm[b - 1]) for a, b in A]
        random.shuffle(B)
    else:
        B = rand_tree(N)
    print(N)
    for a, b in A:
        print(a, b)
    for a, b in B:
        print(*random.sample([a, b], 2))
