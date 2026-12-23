def shift(s, nums):
    n = len(s)
    res = [''] * n
    current_shift = 0
   
    for i in range(n - 1, -1, -1):
        current_shift = (current_shift + nums[i]) % 26
        new_char = (ord(s[i]) - ord('a') + current_shift) % 26
        res[i] = chr(ord('a') + new_char)
       
    return ''.join(res)


print(shift("abc", [3, 5, 9]))
print(shift("aaa", [1, 2, 3]))