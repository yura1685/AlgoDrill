import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'close fractions', 'Fibonacci (deepest)', 'A=0 and tiny C/D', 'huge integers around']
kind = CASES[seed % len(CASES)]
T = 100000
X = 10**18
fib = [1, 1]
while fib[-1] + fib[-2] <= X:
    fib.append(fib[-1] + fib[-2])
out = [str(T)]
for _ in range(T):
    while True:
        if kind == 'random':
            a, b, c, d = (random.randint(1, X) for _ in range(4))
        elif kind == 'close fractions':
            a, b = random.randint(1, X - 10**6), random.randint(1, X)
            c, d = a + random.randint(1, 10**6), b
        elif kind == 'Fibonacci (deepest)':
            i, j = random.randint(len(fib) - 6, len(fib) - 2), random.randint(len(fib) - 6, len(fib) - 2)
            a, b, c, d = fib[i], fib[i + 1], fib[j], fib[j + 1]
        elif kind == 'A=0 and tiny C/D':
            a, b, c, d = 0, random.randint(1, X), random.randint(1, 10), random.randint(X // 2, X)
        else:
            a = random.randint(1, X - 1)
            b, c, d = 1, a + 1, 1
        if a * d > b * c:
            a, b, c, d = c, d, a, b
        if a * d < b * c:
            break
    out.append(f'{a} {b} {c} {d}')
print('\n'.join(out))
print(f'T={T}, {kind}', file=sys.stderr)
