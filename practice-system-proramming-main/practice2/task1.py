def search_insert(listNum, targetValue):
  for i in range(len(listNum)):
    if listNum[i] >= targetValue:
      return i
  return len(listNum)

print(search_insert([1, 3, 5, 6], 5))  
print(search_insert([1, 3, 5, 6], 2))  
print(search_insert([1, 3, 5, 6], 7)) 