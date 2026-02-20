print("Enter a number")
n = int(input())
if n < 2:
    print("Not Prime")
else:
    p = True
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            p = False
            break
    print("Prime" if p else "Not Prime")
