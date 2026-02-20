def Sum():
    total = 0
    n = int(input("How many numbers do you want to add? "))

    for i in range(n):
        num = int(input("Enter number: "))
        total = total + num

    return total


result = Sum()
print(result)
