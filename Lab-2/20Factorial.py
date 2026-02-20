def factor(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f

num = int(input("Enter number: "))
result = factor(num)
print(result)
