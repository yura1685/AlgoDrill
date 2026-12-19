import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['all .', 'random 10% #', 'random 30% #', 'walls with gaps', 'H=2']
EXTRA = [1, 2, 3]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
H, W = (2, 2000) if kind == 'H=2' else (2000, 2000)
G = []
for i in range(H):
    if kind in ('all .', 'H=2'):
        row = ['.'] * W
    elif kind == 'random 10% #':
        row = ['#' if random.random() < 0.1 else '.' for _ in range(W)]
    elif kind == 'random 30% #':
        row = ['#' if random.random() < 0.3 else '.' for _ in range(W)]
    else:  # 斜めの壁にところどころ穴がある
        row = ['#' if (i + j) % 100 == 50 and random.random() < 0.9 else '.' for j in range(W)]
    G.append(row)
G[0][0] = G[H - 1][W - 1] = '.'
print(H, W)
print('\n'.join(''.join(r) for r in G))
print(f'H={H}, W={W}, {kind}', file=sys.stderr)
