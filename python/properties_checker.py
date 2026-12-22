#number properties checker
n=int(input("enter an integer n:"))
if n>0:
    print("positive")
    if n%2==0:
        print("Even")
        if n%5==0:
            print("divisible")
        else:
            print("not divisible")
    else:
        print("odd")
elif n<0:
    print("negative")
else:
    print("zero")
