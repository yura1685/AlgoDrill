import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['N=2000, all 1', 'N=1, a=2000', 'random, sum 2000', 'N=40, all 50']
EXTRA = [2]  # 5 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
if kind == 'N=2000, all 1':
    a = [1] * 2000
elif kind == 'N=1, a=2000':
    a = [2000]
elif kind == 'random, sum 2000':
    a = []
    rest = 2000
    while rest:
        x = min(rest, random.randint(1, 60))
        a.append(x)
        rest -= x
else:
    a = [50] * 40
print(len(a))
print(*a)
print(f'N={len(a)}, sum={sum(a)}' + (', random' if kind.startswith('random') else ''), file=sys.stderr)
