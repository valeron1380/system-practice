def removeDuplicates(nums):
  unique = sorted(set(nums))

  l = len(unique)

  result = unique + [None] * (len(nums) - l)

  return l, result

print(removeDuplicates([1, 1, 2]))
print(removeDuplicates([0, 0, 1, 1, 2, 2, 3]))