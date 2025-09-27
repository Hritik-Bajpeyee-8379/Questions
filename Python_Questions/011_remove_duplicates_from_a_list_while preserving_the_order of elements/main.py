n=int(input("Enter How Many Elements Want To store: "))

Store=[]

for i in range(n):
    a=input("Enter: ")
    Store.append(a)

print(f"List That You Enter: {Store}")


unique=[]

for i in Store:
    if i not in unique:
        unique.append(i)

print(f" Remove Duplication: {unique}")