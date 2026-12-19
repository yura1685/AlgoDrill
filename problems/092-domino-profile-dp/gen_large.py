import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = [(200, 12, 0.0), (12, 200, 0.0), (200, 12, 0.1), (200, 12, 0.3), (12, 200, 0.05)]
if seed >= len(CASES):
    sys.exit()
H, W, p = CASES[seed]
rows = []
for i in range(H):
    rows.append(''.join('#' if random.random() < p else '.' for _ in range(W)))
print(H, W)
print('\n'.join(rows))
print(f'H={H}, W={W}, {int(p * 100)}% #', file=sys.stderr)
