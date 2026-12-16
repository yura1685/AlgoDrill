import random
import sys

random.seed(int(sys.argv[1]))
T = random.randint(1, 5)
print(T)
for _ in range(T):
    N = random.randint(1, 7)
    L = random.randint(1, 2 * N)
    if random.random() < 0.6:
        # 負にならない接頭辞を多めに
        P = []
        d = 0
        for _ in range(L):
            c = '(' if d == 0 or random.random() < 0.55 else ')'
            d += 1 if c == '(' else -1
            P.append(c)
        P = ''.join(P)
    else:
        P = ''.join(random.choice('()') for _ in range(L))
    print(N, P)
