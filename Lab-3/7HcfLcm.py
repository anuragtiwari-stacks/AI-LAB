def compute_hcf(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def compute_lcm(a, b):
    return (a * b) // compute_hcf(a, b)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("HCF =", compute_hcf(x, y))
print("LCM =", compute_lcm(x, y))
