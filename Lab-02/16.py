try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if a == 0 or b == 0:
        raise ZeroDivisionError("Input cannot be zero!")

    print("Division:", a / b)

except ZeroDivisionError as e:
    print("Error:", e)
