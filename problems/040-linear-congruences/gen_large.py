import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
# 'huge answer' は最小の x が数千桁になるケース（答えを 998244353 で割った余りを出力する）
CASES = ['solvable, random M', 'solvable, distinct primes', 'unsolvable', 'same M',
         'huge answer, random M', 'huge answer, distinct primes', 'solvable, random M',
         'huge answer, random M', 'huge answer, distinct primes', 'unsolvable']
kind = CASES[seed % len(CASES)]
N = 1000
X = 10**9


def is_prime(n):  # Miller-Rabin（n < 3.4 * 10^14 で正確）
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


if kind.endswith('distinct primes'):
    Ms = []
    p = X
    while len(Ms) < N:
        p -= 1
        if is_prime(p):
            Ms.append(p)
elif kind == 'same M':
    Ms = [X] * N
else:
    Ms = [random.randint(1, X) for _ in range(N)]
if kind.startswith('huge'):
    x = random.getrandbits(40000)  # 約 12000 桁。答えは x を法の lcm で割った余りになる
else:
    x = random.randint(0, 10**18)
out = [str(N)]
for i, M in enumerate(Ms):
    A = random.randrange(M)
    B = A * x % M
    if kind == 'unsolvable' and i == N - 1:
        A, M = 0, max(M, 2)
        B = 1
    out.append(f'{A} {B} {M}')
print('\n'.join(out))
print(f'N={N}, {kind}', file=sys.stderr)
