# Accept four numbers from the user. Find and display the largest number without using the built-in max()
# function.
n1=int(input("enter n1:"))
n2=int(input("enter n2:"))
n3=int(input("enter n3:"))
n4=int(input("enter n4:"))
if n1>=n2 and n1>=n3 and n1>=n4:
    print("n1 is greater",n1)
elif n2>=n3 and n2>=n4:
    print("n2 is greater",n2)
elif n3>n4:
    print("n3 is greater",n3)
else:
    print("n4 is greater",n4)
