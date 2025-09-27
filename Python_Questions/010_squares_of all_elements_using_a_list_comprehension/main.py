n= int(input("Enter How Many numbers You want To Print: "))

num=[]
square = []

for i in range(n):
    store = int(input("Enter The Number: "))
    num.append(store)

choice=int(input("How Many Square want: "))

# one-liner list comprehension
square = [i ** choice for i in num]

# for i in num:
#     square.append(i ** choice)


print(num)
print(square)

