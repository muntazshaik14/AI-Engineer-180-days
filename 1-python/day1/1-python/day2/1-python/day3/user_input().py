#Q1. Addition Calculator
#Take two numbers and display their sum.
a=int(input("enter a: "))
b=int(input("enter b: "))
print("Addition: ",a+b)
#Q2. Basic Calculator
#Take two numbers and display: Addition, Subtraction, Multiplication, Division
c=int(input("enter c: "))
d=int(input("enter d: "))
print("Addition:",c+d)
print("subtraction:",c-d)
print("multiplication:",c*d)
print("division:",c/d)
#Q3. Even or Odd
#Take a number from the user and check whether it is even or odd using %.
num=int(input("enter num:"))
if num%2==0:
    print("Even")
else:
    print("Odd")
#Q4. Square and Cube
#Take a number and display its square and cube using **.
number=int(input("enter a number:"))
print("square",number**2)
print("cube",number**3)
#Q5. Student Marks Calculator
#Take marks in five subjects and calculate:Total marks, Average marks
s1=int(input("enter sub1:"))
s2=int(input("enter sub2:"))
s3=int(input("enter sub3:"))
s4=int(input("enter sub4:"))
s5=int(input("enter sub5:"))
print("total: ",s1+s2+s3+s4+s5)
print("average:",((s1+s2+s3+s4+s5)/5))