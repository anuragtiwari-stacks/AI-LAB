print("Enter the number to find the factorial: ")
n = int(input())
f = 1
for i in range(1, n+1):
    f *= i
print(f)
