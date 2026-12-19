import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
# (P, A, 説明)。999999937 は 10^9 以下で最大の素数、998244353 の原始根は 3
CASES = [(999999937, None, 'random A'), (998244353, 3, 'primitive root'), (999999937, 1, 'A=1'),
         (999999937, 999999936, 'A=P-1'), (2, 1, 'P=2')]
EXTRA = [0, 1, 2, 3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
P, A, kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
if A is None:
    A = random.randint(2, P - 1)
Q = 3000
print(P, A, Q)
print('\n'.join(str(random.randint(1, P - 1)) for _ in range(Q)))
print(f'P={P}, Q={Q}, {kind}', file=sys.stderr)
