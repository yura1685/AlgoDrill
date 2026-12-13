import random
import sys

random.seed(int(sys.argv[1]))
al = 'ab'[:random.randint(1, 2)] if random.random() < 0.8 else 'abc'
n = random.randint(1, 10)
m = random.randint(1, 30)
if random.random() < 0.3:
    # 周期的な文字列
    base = ''.join(random.choice(al) for _ in range(random.randint(1, 3)))
    S = (base * n)[:n]
    T = (base * m)[:m]
else:
    S = ''.join(random.choice(al) for _ in range(n))
    T = ''.join(random.choice(al) for _ in range(m))
print(S)
print(T)
