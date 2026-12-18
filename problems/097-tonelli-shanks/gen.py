import random
import sys

random.seed(int(sys.argv[1]))
# P - 1 が 2 で何回も割れる素数を多めに含める
PRIMES = [2, 3, 5, 7, 13, 17, 41, 73, 97, 113, 193, 257, 449, 577, 641, 673, 769, 1153, 1409, 2113, 7681, 12289, 40961, 65537]
T = random.randint(1, 10)
print(T)
for _ in range(T):
    P = random.choice(PRIMES)
    if random.random() < 0.5:
        A = random.randrange(P) ** 2 % P
    else:
        A = random.randrange(P)
    print(A, P)
