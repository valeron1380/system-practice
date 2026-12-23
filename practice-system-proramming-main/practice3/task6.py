def max_square(matrix):
    if not matrix or not matrix[0]:
        return 0, []

    rows = len(matrix)
    cols = len(matrix[0])

    dp = [[0] * cols for _ in range(rows)]
    max_side = 0

    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == "1":
                if i == 0 or j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1

                if dp[i][j] > max_side:
                    max_side = dp[i][j]

    area = max_side * max_side
    square_matrix = [["1"] * max_side for _ in range(max_side)]
    
    return area, square_matrix

m = [
    ["1", "0", "1", "0", "0"],
    ["1", "0", "1", "1", "1"],
    ["1", "1", "1", "1", "1"],
    ["1", "0", "0", "1", "0"]
]

area, res_matrix = max_square(m)
print(area)
for row in res_matrix:
    print(*row)
