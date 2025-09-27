first = int(input("Enter Your Number Where You From The Start: "))
second = int(input("Enter Your Number End: "))

print(f"The Even Number Between {first} and {second} are : ",end="")
for i in range(first,second+1):
    if(i%2 == 0):
        print(f"{i},",end="")

print()



evens = [str(i) for i in range(first, second + 1) if i % 2 == 0]
print(f"The Even Number Between {first} and {second} are : {', '.join(evens)}")