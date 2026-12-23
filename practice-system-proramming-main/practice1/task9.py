def count_ones(num):
    binary_str = bin(num) # перевод целого числа из десятичной системы в двоичную
    return binary_str.count('1')

print(count_ones(11))
print(count_ones(128))