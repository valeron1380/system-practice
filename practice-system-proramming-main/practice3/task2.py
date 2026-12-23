def f(matrix, diag=True):
    n = len(matrix)
    res = []
    for i in range(n):
        if diag:
            res.append(matrix[i][i])
        else:
            res.append(matrix[n - 1 - i][i])
    print(*res)


matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
f(matrix)
f(matrix, diag=False)