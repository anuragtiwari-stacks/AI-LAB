def is_palindrome(s):
    if s == s[::-1]:
        return "Palindrome"
    else:
        return "Not Palindrome"

text = input("Enter a string: ")
result = is_palindrome(text)
print(result)
