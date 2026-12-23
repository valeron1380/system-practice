def min_sum(num):
    digits = sorted(str(num))
    
    first_num = int(digits[0] + digits[2])
    second_num = int(digits[1] + digits[3])

    return first_num + second_num

print(min_sum(2932))
print(min_sum(4009))