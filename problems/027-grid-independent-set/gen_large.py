import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['all .', 'random 30% #', 'random 10% #', 'checkerboard #', 'stripes']
EXTRA = [1, 2]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
kind = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
H = W = 200
rows = []
for i in range(H):
    if kind == 'all .':
        rows.append('.' * W)
    elif kind == 'random 30% #':
        rows.append(''.join('#' if random.random() < 0.3 else '.' for _ in range(W)))
    elif kind == 'random 10% #':
        rows.append(''.join('#' if random.random() < 0.1 else '.' for _ in range(W)))
    elif kind == 'checkerboard #':
        rows.append(''.join('#' if (i + j) % 2 == 0 and (i // 3 + j // 3) % 2 else '.' for j in range(W)))
    else:
        rows.append(''.join('#' if j % 5 == 4 and i % 50 else '.' for j in range(W)))
print(H, W)
print('\n'.join(rows))
print(f'H={H}, W={W}, {kind}', file=sys.stderr)
