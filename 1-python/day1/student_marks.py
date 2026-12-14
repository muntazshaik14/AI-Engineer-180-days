#Write a Python program to accept marks in 5 subjects from the user and calculate the total marks and percentage.
sub1=int(input("enter sub1: "))
sub2=int(input("enter sub2: "))
sub3=int(input("enter sub3: "))
sub4=int(input("enter sub4: "))
sub5=int(input("enter sub5: "))
total=sub1+sub2+sub3+sub4+sub5
percentage=(total/500)*100
print("tetal marks: ",total)
print("percentage: ",percentage)