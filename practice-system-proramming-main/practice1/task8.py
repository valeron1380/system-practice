def longest_palindrome(text):
    longest = ""

    for i in range(len(text)):
        for j in range(i + 1, len(text) + 1):
            sub = text[i:j]
            if sub == sub[::-1] and len(sub) > len(longest):
                longest = sub
    return longest            

print(longest_palindrome("bab1234abacd"))
print(longest_palindrome("kjNNMs"))