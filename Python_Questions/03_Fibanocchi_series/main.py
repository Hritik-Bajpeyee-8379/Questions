while True:
    n = int(input("Enter a number: "))

    a = 0
    b = 1
    fib_list = []

    while b <= n:
        fib_list.append(b)
        a, b = b, a + b

    print("Fibonacci numbers up to", n, "are:")
    print(" ".join(map(str, fib_list)))  # prints on one line

    again = input("Do you want to try again? (y/n): ").lower()
    if again != 'y':
        print("Goodbye!")
        break
