import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
# P - 1 が 2 で何回も割れる素数（469762049 = 7 * 2^26 + 1 など）と、そうでない素数
CASES = [('P-1 has many 2s', [998244353, 469762049, 167772161, 754974721, 7340033]),
         ('P = 999999937', [999999937]), ('mixed primes', [2, 3, 5, 65537, 999999893, 999999929, 469762049]),
         ('A = 0 or 1', [998244353])]
if seed >= 10:
    sys.exit()
kind, primes = CASES[seed % len(CASES)]
T = 50000
out = [str(T)]
for _ in range(T):
    P = random.choice(primes)
    if kind == 'A = 0 or 1':
        A = random.randint(0, 1)
    elif random.random() < 0.5:
        A = random.randrange(P) ** 2 % P
    else:
        A = random.randrange(P)
    out.append(f'{A} {P}')
print('\n'.join(out))
print(f'T={T}, {kind}', file=sys.stderr)
