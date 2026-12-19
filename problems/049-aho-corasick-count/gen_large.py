import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random ab', 'all a, many short patterns', 'all a, a^k patterns', 'random 26 letters', 'one long pattern']
EXTRA = [0, 3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
L = 200000
if kind == 'random ab':
    T = ''.join(random.choice('ab') for _ in range(L))
    P = [''.join(random.choice('ab') for _ in range(random.randint(1, 10))) for _ in range(36000)]
elif kind == 'all a, many short patterns':
    T = 'a' * L
    P = ['a'] * L
elif kind == 'all a, a^k patterns':
    T = 'a' * L
    P = []
    k = 1
    while sum(map(len, P)) + k <= L:
        P.append('a' * k)
        k += 1
elif kind == 'random 26 letters':
    al = 'abcdefghijklmnopqrstuvwxyz'
    T = ''.join(random.choice(al) for _ in range(L))
    P = [''.join(random.choice(al[:3]) for _ in range(random.randint(1, 3))) for _ in range(100000)]
else:
    T = 'ab' * (L // 2)
    P = ['ab' * (L // 4)]
while sum(map(len, P)) > L:
    P.pop()
print(T)
print(len(P))
print('\n'.join(P))
print(f'|T|={len(T)}, N={len(P)}, {kind}', file=sys.stderr)
