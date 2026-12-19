import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['products of two primes near 10^9', 'primes near 10^18', 'squares of primes', 'random', 'smooth numbers']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]


def is_prime(n):  # Miller-Rabin（64 ビットの範囲で正確）
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def rand_prime(lo, hi):
    while True:
        n = random.randint(lo, hi)
        if is_prime(n):
            return n


T = 100
out = [str(T)]
for _ in range(T):
    if kind == 'products of two primes near 10^9':
        N = rand_prime(5 * 10**8, 10**9) * rand_prime(5 * 10**8, 10**9)
    elif kind == 'primes near 10^18':
        N = rand_prime(10**18 - 10**12, 10**18)
    elif kind == 'squares of primes':
        N = rand_prime(5 * 10**8, 10**9) ** 2
    elif kind == 'random':
        N = random.randint(1, 10**18)
    else:
        N = 1
        while True:
            p = random.choice([2, 3, 5, 7, 11, 13, 17, 19, 23])
            if N * p > 10**18:
                break
            N *= p
    out.append(str(N))
print('\n'.join(out))
print(f'T={T}, {kind}', file=sys.stderr)
