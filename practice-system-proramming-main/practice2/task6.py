def longestCommonPrefix(strs):
    if not strs:
        return ""

    words = sorted([word.lower() for word in strs])

    first = words[0]
    last = words[-1]
    prefix = ""

    for i in range(min(len(first), len(last))):
        if first[i] == last[i]:
            prefix += first[i]
        else:
            break

    return prefix

print(longestCommonPrefix(["flight", "fLat", "FLOW", "flexible"])) 
print(longestCommonPrefix(["hexlet", "Pycharm", "programming", "python", "SOFTWARE"]))