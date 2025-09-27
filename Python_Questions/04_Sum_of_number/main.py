def Sumuptofor(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

def SumuptoWhile(n):
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    return total

def Sumuptoformula(n):
    total = (n * (n + 1)) // 2
    return total

def main():
    while True:
        n = int(input("Enter The Number: "))
        print(f"The Sum of Number from 1 to {n} using For Loop = {Sumuptofor(n)}")
        print(f"The Sum of Number from 1 to {n} using While Loop = {SumuptoWhile(n)}")
        print(f"The Sum of Number from 1 to {n} using Formula = {Sumuptoformula(n)}")
        
        assert Sumuptofor(n) == SumuptoWhile(n) == Sumuptoformula(n), "Mismatch found!"

        again = input("Do you want to try again? (y/n): ").lower()
        if again != 'y':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
