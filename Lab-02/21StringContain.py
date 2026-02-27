def check_string(s):
    if 's' in s or 'S' in s:
        return "The string is containing the letter 's'"
    else:
        return "The string doesn't contain the letter 's'"

text = input("Enter a string: ")
result = check_string(text)
print(result)
