def find_three_sum(listNums, targetValue):
    listNums.sort()
    res = set()
    n = len(listNums)

    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if listNums[i] + listNums[j] + listNums[k] == targetValue:
                    res.add((listNums[i], listNums[j], listNums[k]))

    answer = []
    for t in sorted(res):     
        answer.append(list(t)) 
    return answer

print(find_three_sum([-1, 0, 1, 2, -1, -4], 0))
print(find_three_sum([0, 0, 0], 0))