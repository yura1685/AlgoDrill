import random
import sys

random.seed(int(sys.argv[1]))
T = random.randint(1, 10)
print(T)
for _ in range(T):
    X = random.choice([5, 20, 60])
    while True:
        a, b, c, d = random.randint(0, X), random.randint(1, X), random.randint(1, X), random.randint(1, X)
        if a * d < b * c:
            break
        if a * d > b * c and a > 0:
            a, b, c, d = c, d, a, b
            break
    print(a, b, c, d)
