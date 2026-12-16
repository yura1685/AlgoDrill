N = int(input())
S = input()
R = [S[i:] + S[:i] for i in range(N)]
print(sum(r < S for r in R), sum(r == S for r in R), sum(r > S for r in R))
