import random
import sys

random.seed(int(sys.argv[1]))
H = random.randint(1, 6)
W = random.randint(2 if H == 1 else 1, 6)
cells = [(i, j) for i in range(H) for j in range(W)]
random.shuffle(cells)
G = [['#' if random.random() < 0.2 else '.' for _ in range(W)] for _ in range(H)]
(si, sj), (gi, gj) = cells[0], cells[1]
G[si][sj] = 'S'
G[gi][gj] = 'G'
for i, j in cells[2:2 + random.randint(0, min(4, len(cells) - 2))]:
    G[i][j] = 'o'
print(H, W)
for row in G:
    print(''.join(row))
