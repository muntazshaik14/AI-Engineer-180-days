#Write a program to check whether a number is even or odd.
num=int(input("enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

#Write a program to check whether a person is eligible to vote (age 18 or above).
age=int(input("enter person's age: "))
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not eligible")