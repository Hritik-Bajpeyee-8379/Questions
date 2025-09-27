def swap_pythonic(a, b):
    a, b = b, a
    return a, b

def swap_arithmetic(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b

def swap_xor(a, b):
    a = a ^ b
    b = a ^ b
    a = a ^ b
    return a, b

a = int(input("Enter number a: "))
b = int(input("Enter number b: "))


x, y = swap_pythonic(a, b)
print(f"Pythonic Swap: a = {x}, b = {y}")

x, y = swap_arithmetic(a, b)
print(f"Arithmetic Swap: a = {x}, b = {y}")

x, y = swap_xor(a, b)
print(f"XOR Swap: a = {x}, b = {y}")
