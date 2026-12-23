def reverseVowels(line):
    vowels = "aeiouyAEIOUY"
    found_vowels = []
    for char in line:         
        if char in vowels:     
            found_vowels.append(char)  

    result = ""

    for char in line:
        if char in vowels:
            result += found_vowels.pop()
        else: 
            result += char

    return result

print(reverseVowels("hEllo WOrld"))
print(reverseVowels("IceCreAm"))