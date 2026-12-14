import random
import sys

random.seed(int(sys.argv[1]))
al = 'abc'[:random.randint(1, 3)]
S = ''.join(random.choice(al) for _ in range(random.randint(1, 20)))
T = ''.join(random.choice(al) for _ in range(random.randint(1, 20)))
if random.random() < 0.3:
    # 長めの共通部分を埋め込む
    u = ''.join(random.choice(al) for _ in range(random.randint(1, 10)))
    S = S[:len(S) // 2] + u + S[len(S) // 2:]
    T = T[:len(T) // 3] + u + T[len(T) // 3:]
print(S)
print(T)
