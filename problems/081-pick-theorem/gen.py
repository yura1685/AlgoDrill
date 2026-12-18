import random
import sys

random.seed(int(sys.argv[1]))
# x 方向に単調な多角形（下側の折れ線を左から右へ、上側の折れ線を右から左へ）
k = random.randint(1, 5)
xs = sorted(random.sample(range(-8, 9), k + 1))
lo = []
hi = []
for _ in xs:
    a = random.randint(-8, 7)
    b = random.randint(a + 1, 8)
    lo.append(a)
    hi.append(b)
P = [(x, y) for x, y in zip(xs, lo)] + [(x, y) for x, y in zip(xs[::-1], hi[::-1])]
if random.random() < 0.5:
    P = P[::-1]
s = random.randrange(len(P))
P = P[s:] + P[:s]
print(len(P))
for x, y in P:
    print(x, y)
