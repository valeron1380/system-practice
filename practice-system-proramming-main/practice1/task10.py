def fib(n):
    a = 0
    b = 1
    result = []

    for _ in range(n):
        result.append(a)
        c = a + b
        a = b 
        b = c 
    
    return result

print(fib(7))
print(fib(15))