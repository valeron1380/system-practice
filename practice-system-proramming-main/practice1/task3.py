def findTarget(targetValue, line):
    count = 0
    for char in line: 
        if char in targetValue:
            count += 1
    return count

targetValue = "aA"  
line = "aAAbb"

print(findTarget(targetValue, line))
