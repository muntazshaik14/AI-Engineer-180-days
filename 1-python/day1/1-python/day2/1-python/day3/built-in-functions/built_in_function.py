#Create a program that:
#1. Takes student name as input.
#2. Takes marks as input.
#3. Displays the name length.
#4. Displays the marks rounded to 1 decimal place.
#5. Displays the data type of marks.
name=input("enter name: ")
marks=float(input("enter marks: "))
print(len(name))
print(round(marks,1))
print(type(marks))