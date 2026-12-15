#Write a program to divide two numbers using try and except.
#Handle the error when the user enters text instead of a number.
try:
    a=int(input("enter a: "))
    b=int(input("enter b: "))
    print("Division: ",a/b)
except ZeroDivisionError:
    print("not divisible by zero")
except ValueError:
    print("enter valid value")

