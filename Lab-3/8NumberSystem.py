def decimal_to_binary(n):
    return bin(n)[2:]

def decimal_to_hex(n):
    return hex(n)[2:].upper()

def hex_to_octal(h):
    return oct(int(h, 16))[2:]

def binary_to_decimal(b):
    return int(b, 2)


# Testing:
print("Decimal to Binary:", decimal_to_binary(10))
print("Decimal to Hex:", decimal_to_hex(50))
print("Hex to Octal:", hex_to_octal("1A"))
print("Binary to Decimal:", binary_to_decimal("1010"))
