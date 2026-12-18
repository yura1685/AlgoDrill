N = int(input())
A = list(map(int, input().split()))


def sum_of_max(A):
    # すべての区間の最大値の和（同じ値は最も左のものが担当）
    n = len(A)
    left = [0] * n
    stack = []
    for i in range(n):
        while stack and A[stack[-1]] < A[i]:
            stack.pop()
        left[i] = stack[-1] if stack else -1
        stack.append(i)
    right = [0] * n
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and A[stack[-1]] <= A[i]:
            stack.pop()
        right[i] = stack[-1] if stack else n
        stack.append(i)
    return sum(A[i] * (i - left[i]) * (right[i] - i) for i in range(n))


# 最小値の和は、符号を反転した列の最大値の和の符号を反転したもの
print(sum_of_max(A) + sum_of_max([-a for a in A]))
