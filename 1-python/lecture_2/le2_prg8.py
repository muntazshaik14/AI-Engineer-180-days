# Accept an integer from the user and determine:
# • Whether it is positive, negative or zero.
# • Whether it is even or odd.
# • Whether it is divisible by 7.
# Display all three results.
n=int(input("enter integer: "))
if n>0:
    print("positive")
elif n<0:
    print("negative")
else:
    print("zero")
if n%2==0:
    print("even")
else:
    print("odd")
if n%7==0:
    print("divisible by 7")
else:
    print("not divisible by 7")