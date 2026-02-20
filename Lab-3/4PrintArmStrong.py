print("Armstrong numbers between 1 and 1000 are:")

for num in range(1, 1001):
    temp = num
    result = 0

    while temp > 0:
        digit = temp % 10
        result += digit ** 3
        temp //= 10

    if result == num:
        print(num)
