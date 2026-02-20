n = int(input("How many numbers do you want to enter? "))
arr = []

print("Enter numbers:")

for i in range(n):
    arr.append(int(input()))

for num in arr:
    if num > 1:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num)
