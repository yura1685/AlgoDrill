import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['one pair, isomorphic', 'one pair, one leaf moved', 'paths', 'stars', 'N=10 each']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]


def rand_tree(n):
    return [(random.randint(1, v - 1), v) for v in range(2, n + 1)]


def relabel(edges, n):
    perm = list(range(1, n + 1))
    random.shuffle(perm)
    E = [(perm[a - 1], perm[b - 1]) if random.random() < 0.5 else (perm[b - 1], perm[a - 1]) for a, b in edges]
    random.shuffle(E)
    return E


tests = []
if kind == 'one pair, isomorphic':
    N = 100000
    A = rand_tree(N)
    tests.append((N, relabel(A, N), relabel(A, N)))
elif kind == 'one pair, one leaf moved':
    N = 100000
    A = rand_tree(N)
    B = A[:]
    B[-1] = (random.randint(1, N - 2), N)  # 葉 N の親だけ変える
    tests.append((N, relabel(A, N), relabel(B, N)))
elif kind == 'paths':
    N = 100000
    A = [(v - 1, v) for v in range(2, N + 1)]
    tests.append((N, relabel(A, N), relabel(A, N)))
elif kind == 'stars':
    N = 100000
    A = [(1, v) for v in range(2, N + 1)]
    tests.append((N, relabel(A, N), relabel(A, N)))
else:
    for _ in range(10000):
        A = rand_tree(10)
        B = A if random.random() < 0.5 else rand_tree(10)
        tests.append((10, relabel(A, 10), relabel(B, 10)))
out = [str(len(tests))]
for N, A, B in tests:
    out.append(str(N))
    out += [f'{a} {b}' for a, b in A]
    out += [f'{a} {b}' for a, b in B]
print('\n'.join(out))
print(f'T={len(tests)}, {kind}', file=sys.stderr)
