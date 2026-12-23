def lastword_length(line):
    result = ""

    for char in line:
        if char.isalpha():
            result += char
        else: 
            result += " "

    words = result.split()
    return len(words[-1])

print(lastword_length("hello students"))
print(lastword_length("fly me to the moon "))
print(lastword_length("I found answer in first book."))