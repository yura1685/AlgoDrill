T = input()
N = int(input())
for _ in range(N):
    P = input()
    print(sum(1 for i in range(len(T) - len(P) + 1) if T[i:i + len(P)] == P))
