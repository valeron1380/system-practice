def f(n):
    length = len(n)
    num = int(n)
    
    candidates = []
    
    candidates.append(10 ** (length - 1) - 1)
    candidates.append(10 ** length + 1)
    
    half_len = (length + 1) // 2
    prefix = int(n[:half_len])
    
    for step in [-1, 0, 1]:
        p = str(prefix + step)
        
        if length % 2 == 0:
            palindrom_str = p + p[::-1]
        else:
            palindrom_str = p + p[:-1][::-1]
            
        candidates.append(int(palindrom_str))
    
    best_answer = None
    min_diff = None
    
    for cand in candidates:
        if cand == num:
            continue
            
        diff = abs(cand - num)
        
        if min_diff is None or diff < min_diff:
            min_diff = diff
            best_answer = cand
        elif diff == min_diff:
            if cand < best_answer:
                best_answer = cand
                
    return str(best_answer)

print(f("123"))  
print(f("1"))    