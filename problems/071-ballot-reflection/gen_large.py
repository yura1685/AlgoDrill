import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['short P', 'one long P', 'random', 'N=10^6 everywhere']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]


def nonneg(L):
    P = []
    d = 0
    for _ in range(L):
        c = '(' if d == 0 or random.random() < 0.55 else ')'
        d += 1 if c == '(' else -1
        P.append(c)
    return ''.join(P)


tests = []
if kind == 'short P':
    for _ in range(100000):
        tests.append((random.randint(1, 10**6), random.choice(['()', '((', '))', ')('])))
elif kind == 'one long P':
    tests.append((10**6, nonneg(200000)))
elif kind == 'random':
    rest = 200000
    while rest > 0 and len(tests) < 100000:
        L = min(rest, random.randint(1, 2000))
        N = random.randint((L + 1) // 2, 10**6)
        tests.append((N, nonneg(L) if random.random() < 0.7 else ''.join(random.choice('()') for _ in range(L))))
        rest -= L
else:
    for _ in range(1000):
        tests.append((10**6, nonneg(200)))
out = [str(len(tests))] + [f'{N} {P}' for N, P in tests]
print('\n'.join(out))
print(f'T={len(tests)}, {kind}', file=sys.stderr)
