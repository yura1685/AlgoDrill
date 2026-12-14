from fractions import Fraction
from itertools import combinations

N, K = map(int, input().split())
AB = [tuple(map(int, input().split())) for _ in range(N)]
best = max(Fraction(sum(AB[i][0] for i in c), sum(AB[i][1] for i in c))
           for c in combinations(range(N), K))
print(f'{best.numerator}/{best.denominator}')
