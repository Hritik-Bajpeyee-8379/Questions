import random

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))


if a > b:
    print("First number should be smaller than second number")
    exit()


c = int(input("How many random numbers to print: "))

if c > (b - a + 1):
    print("Not enough unique numbers in the range")
    exit()

numbers = random.sample(range(a, b + 1), c)

for num in numbers:
    print(num)
