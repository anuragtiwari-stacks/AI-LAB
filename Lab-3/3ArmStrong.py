num = int(input("Enter a number: "))
temp = num
result = 0

while temp > 0:
    digit = temp % 10
    result += digit ** 3
    temp //= 10

if result == num:
    print(num, "is an Armstrong Number")
else:
    print(num, "is NOT an Armstrong Number")
