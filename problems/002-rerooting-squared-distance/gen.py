import random
import sys

random.seed(int(sys.argv[1]))
N = random.randint(1, 9)
print(N)
print(*[random.randint(1, random.choice([3, 10**9])) for _ in range(N)])
# 頂点番号をシャッフルし、辺の向きと順番もランダムにする（「u_i が親」のような思い込みを見つけるため）
perm = list(range(1, N + 1))
random.shuffle(perm)
E = []
for i in range(2, N + 1):
    u, v = perm[random.randint(1, i - 1) - 1], perm[i - 1]
    if random.random() < 0.5:
        u, v = v, u
    E.append((u, v, random.randint(1, random.choice([3, 10**9]))))
random.shuffle(E)
for e in E:
    print(*e)
