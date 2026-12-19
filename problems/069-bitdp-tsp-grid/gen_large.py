import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['open grid, 14 o', 'random walls, 14 o', 'maze, 14 o', 'unreachable o', 'no o']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
H = W = 200
if kind == 'random walls, 14 o':
    G = [['#' if random.random() < 0.3 else '.' for _ in range(W)] for _ in range(H)]
elif kind == 'maze, 14 o':  # 1 行おきの壁に、端だけ通れる穴を交互に開ける（長い一本道）
    G = [['.'] * W for _ in range(H)]
    for i in range(1, H, 2):
        G[i] = ['#'] * W
        G[i][W - 1 if i % 4 == 1 else 0] = '.'
else:
    G = [['.'] * W for _ in range(H)]
free = [(i, j) for i in range(H) for j in range(W) if G[i][j] == '.']
random.shuffle(free)
(si, sj), (gi, gj) = free[0], free[1]
G[si][sj] = 'S'
G[gi][gj] = 'G'
K = 0 if kind == 'no o' else 14
for i, j in free[2:2 + K]:
    G[i][j] = 'o'
if kind == 'unreachable o':  # 最後の o を壁で囲む
    i, j = free[2 + K - 1]
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= i + di < H and 0 <= j + dj < W and G[i + di][j + dj] == '.':
            G[i + di][j + dj] = '#'
print(H, W)
print('\n'.join(''.join(r) for r in G))
print(f'H={H}, W={W}, {kind}', file=sys.stderr)
