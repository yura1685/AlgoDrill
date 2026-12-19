import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(200, 12, 0.0), (12, 200, 0.0), (200, 12, 0.1), (200, 12, 0.3), (12, 200, 0.05)]
EXTRA = [2, 3, 4]  # 6 件目以降は、乱数で中身が変わる種類を繰り返す
if seed >= 10:
    sys.exit()
H, W, p = CASES[seed if seed < len(CASES) else EXTRA[seed % len(EXTRA)]]
rows = []
for i in range(H):
    rows.append(''.join('#' if random.random() < p else '.' for _ in range(W)))
print(H, W)
print('\n'.join(rows))
print(f'H={H}, W={W}, {int(p * 100)}% #', file=sys.stderr)
