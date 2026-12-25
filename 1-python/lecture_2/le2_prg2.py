# Accept the student's name, college, branch and roll number. Create a single string containing all these details
# and display them on separate lines with proper spacing.
# Also display the total length of the string.
name=input("enter name:")
college=input("enter college:")
branch=input("enter branch:")
roll=int(input("enter roll_no:"))
roll_no=str(roll)
student_details="Name:\t"+name+"\ncollege\t"+college+"\nbranch\t"+branch+"\nRoll\t"+roll_no
print(student_details)
print(len(student_details))