print("Enter a number: ")
n = int(input())
s = sum(int(d)**3 for d in str(n))
print("It is Armstrong Number" if s == n else "It is not Armstrong Number")
