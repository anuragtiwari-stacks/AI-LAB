import math

try:
    print(math.exp(50000))
except OverflowError as e:
    print("Overflow Error:", e)
