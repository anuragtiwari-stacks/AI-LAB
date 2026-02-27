def canMeasureWater(jug1, jug2, target):
    if target == 0:
        return True

    if target > jug1 + jug2:
        return False

    return target % gcd(jug1, jug2) == 0

def gcd(a, b):
    while b != 0:
        temp = b
        b = a % b
        a = temp
    return a


print(canMeasureWater(4, 3, 2))
