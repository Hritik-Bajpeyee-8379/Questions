def factorial_Loop(n):
    result = 1

    for i in range(2,n+1):
        result*= i
    return result

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1);

num=int(input("Enter Your Number You Want To Factoria: "))

result=factorial_Loop(num)
result_2 =factorial(num)

print(f"The Factorial of  {num}  using Loop is : {result}")
print(f"The Factorial of  {num}  using Recursive is : {result_2}")


