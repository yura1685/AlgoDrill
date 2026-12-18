import random
import sys

random.seed(int(sys.argv[1]))
T = random.randint(1, 5)
print(T)
for _ in range(T):
    t = random.random()
    if t < 0.3:
        N = random.randint(1, 10**10)
    elif t < 0.6:
        # 小さい素数の積
        N = 1
        while N * 50 < 10**10 and random.random() < 0.8:
            N *= random.choice([2, 3, 5, 7, 11, 13, 41, 43])
    else:
        # 1e5 程度の素数どうしの積や平方
        ps = [p for p in range(99900, 100000) if all(p % q for q in range(2, 317))]
        a = random.choice(ps)
        b = random.choice(ps + [a])
        N = a * b
    print(N)
