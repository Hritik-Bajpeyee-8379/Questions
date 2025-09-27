n = int(input("Enter an integer: "))
s = 0

while n > 0:
    digit = n % 10     # get last digit
    s += digit         # add it to sum
    n //= 10           # remove last digit

print("Sum of digits:", s)

print("Using String Method")

d =input("Enter number: ")
e = sum(int(digit) for digit in d)

print("Sum of digits python Method:", s)
