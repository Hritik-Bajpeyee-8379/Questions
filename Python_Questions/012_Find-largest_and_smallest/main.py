def check(numbers):
    
    smallest = numbers[0]
    largest = numbers[0]

    for num in numbers:
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num

    return smallest,largest


def main():

            
    n = int(input("Enter How Many Numbers you want to print in list: "))

    num =[]

    for i in range(n):
        a =int(input("Enter: "))
        num.append(a)
    print(f"The List is: {num}")

    small ,large=check(num)
    print(f" In The Given List {num} are Smallest {small} and Largest: {large}")
if __name__ == "__main__":
    main()