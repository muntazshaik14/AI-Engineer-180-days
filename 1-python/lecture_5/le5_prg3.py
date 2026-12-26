# Using a for loop:
# • Calculate total and average marks.
# • Find the highest and lowest marks.
# • Count passed and failed students (passing marks: 40).
# • Store passed students' marks in a separate list.
marks = [78, 92, 45, 88, 32, 67, 95, 29]
total=0
highest=78
lowest=78
count=0
passed=0
failed=0
passed_marks=[]
for i in marks:
    total+=i
    if i<lowest:
        lowest=i
    if i>=40:
        passed+=1
        passed_marks.append(i)        
    else:
        failed+=1
    if i>highest:
        highest=i
avg=total/len(marks)
print("Total marks:", total)
print("Average marks:", avg)
print("Highest marks:", highest)
print("Lowest marks:", lowest)
print("Passed students:", passed)
print("Failed students:", failed)
print("Passed marks:", passed_marks)