a=int(input("enter a: "))
b=int(input("enter b: "))
print("1.addition")
print("2.subtraction")
print("3.division")
print("4.multiplication")
select=int(input("enter your choice: "))
if select==1:
    print(a+b)
elif select==2:
    print(a-b)
elif select==3:
    print(a*b)
elif select==4:
    print(a/b)
else:
    print("None") 
