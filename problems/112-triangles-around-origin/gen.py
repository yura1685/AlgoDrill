import random
import sys
from math import gcd

random.seed(int(sys.argv[1]))
R = random.choice([2, 3, 10])
pts = {}
for _ in range(random.randint(3, 25)):
    x, y = random.randint(-R, R), random.randint(-R, R)
    if x or y:
        g = gcd(x, y)
        pts[x // g, y // g] = (x, y)
for x, y in ((1, 0), (0, 1), (-1, 0)):  # 少なくとも 3 点にする
    if len(pts) < 3 and (x, y) not in pts:
        pts[x, y] = (x, y)
pts = list(pts.values())
random.shuffle(pts)
print(len(pts))
for x, y in pts:
    print(x, y)
