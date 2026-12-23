def find_department(listPapers, k):
    k = k % sum(listPapers)
    for i in range(len(listPapers)):
        if k < listPapers[i]:
            return i
        k = k - listPapers[i]


print(find_department([5, 1, 5], 22))  
print(find_department([3, 4, 1, 2], 25))