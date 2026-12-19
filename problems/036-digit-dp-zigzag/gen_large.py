import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['full range, M=10^4', 'random', 'M=1', 'L=R', 'M=9999']
EXTRA = [1]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
X = 10**18
if kind == 'full range, M=10^4':
    L, R, M = 1, X, 10**4
elif kind == 'random':
    L = random.randint(1, X)
    R = random.randint(L, X)
    M = random.randint(1, 10**4)
elif kind == 'M=1':
    L, R, M = 1, X, 1
elif kind == 'L=R':
    L = R = 918273645546372819
    M = 7
else:
    L, R, M = 123456789, X - 1, 9999
print(L, R, M)
print(f'L={L}, R={R}, M={M}', file=sys.stderr)
