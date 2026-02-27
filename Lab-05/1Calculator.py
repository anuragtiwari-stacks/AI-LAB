import math
from sympy import symbols, integrate, diff

x = symbols('x')

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Power")
print("6. Factorial")
print("7. Square Root")
print("8. Cube Root")
print("9. Integration")
print("10. Derivative")

choice = int(input("Enter your choice (1-10): "))

if choice == 1:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a + b)

elif choice == 2:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a - b)

elif choice == 3:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a * b)

elif choice == 4:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if b == 0:
        print("Error: Division by zero!")
    else:
        print("Result =", a / b)

elif choice == 5:
    a = float(input("Enter base: "))
    b = float(input("Enter exponent: "))
    print("Result =", a ** b)

elif choice == 6:
    n = int(input("Enter a number: "))
    print("Result =", math.factorial(n))

elif choice == 7:
    n = float(input("Enter a number: "))
    print("Result =", math.sqrt(n))

elif choice == 8:
    n = float(input("Enter a number: "))
    print("Result =", n ** (1/3))

elif choice == 9:
    expr = input("Enter expression in x: ")
    result = integrate(expr, x)
    print("Integral =", result, "+ C")

elif choice == 10:
    expr = input("Enter expression in x: ")
    result = diff(expr, x)
    print("Derivative =", result)

else:
    print("Invalid Choice!")
