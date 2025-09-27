def Prime_No(n):
    if n<=1:
        return False
    if n ==2:
        return  True
    if n%2==0:
        return False
    
    for i in range(3,int(n**0.5)+1):
        if n%i == 0:
            return False
    return True

def main():
    print("Type a number to check, or type 'exit' to end.")
    while True:
        user_input = int(input("Enter number (or 'e'): ").strip().lower())
        if user_input in ('e', 'quit'):
            print("Bye!")
            break
        try:
            num = int(user_input)
        except ValueError:
            print("Not a valid integer. Try again.")
            continue
        
        print(f"{num} is {'prime' if Prime_No(num) else 'not prime'}.\n")

if __name__ == "__main__":
    main()
