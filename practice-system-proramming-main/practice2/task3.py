def find_range(nums, target_num):
  if target_num not in nums:
    return [-1, -1]

  first = nums.index(target_num)

  last = len(nums) - 1 - nums[::-1].index(target_num)

  return [first, last]

print(find_range([5, 7, 7, 8, 8, 8, 8, 10], 8))

print(find_range([5, 7, 7, 8, 8, 8, 8, 10], 3))