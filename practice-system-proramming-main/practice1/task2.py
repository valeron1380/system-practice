def abbreviate_full_name(full_name):
    words = full_name.upper().split()
    first = words[0][0]
    second = words[1][0]
    third = words[2][0]
    return f"{first}.{second}.{third}."


print(abbreviate_full_name("иванов матвей артемович"))