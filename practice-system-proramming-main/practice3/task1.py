rows = int(input())
cols = int(input())
nums = list(map(int, input().split()))

matrix = []
for start in range(0, rows * cols, cols):
    matrix.append(nums[start : start + cols])

for row in matrix:
    print(*row)