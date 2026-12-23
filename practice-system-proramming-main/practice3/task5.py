# 5.1
def find_occurrences(matrix, target):
    indices = []
    n = len(matrix)
    
    for i in range(n):
        for k in range(n):
            if matrix[i][k] == target:
                indices.append([i, k])
                
    return len(indices), indices

matrix = [[5, 7], [3, 7]]

count1, idx1 = find_occurrences(matrix, 7)
print(f"{count1}, {idx1}")  

count2, idx2 = find_occurrences(matrix, 10)
print(f"{count2}, {idx2}")  


# 5.2
def transpose(matrix):
    n = len(matrix)
    result = []  
    
    for i in range(n):
        new_row = []  
        for j in range(n):
            new_row.append(matrix[j][i])
        result.append(new_row) 
        
    return result

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(transpose(m))  
 


# 5.3
def f(n, matrix):
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True

print(f(3, [[0, 1, 2], [1, 5, 3], [2, 3, 4]]))
print(f(3, [[0, 0, 0], [0, 0, 0], [1, 0, 0]]))  
