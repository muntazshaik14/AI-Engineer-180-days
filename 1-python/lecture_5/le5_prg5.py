# Accept an employee ID from the user.
# • Search for the ID using linear search.
# • Display all matching index positions.
# • Count the total occurrences.
# • Display "Employee not found" if the ID does not exist.
employees = (101, 105, 108, 112, 105, 120, 105)
id=int(input("enter employee id:"))
count=0
for i in range(len(employees)):
    if employees[i]==id:
        print("found at index:",i)
        count += 1
if count>0:
    print("total occurances:",count)
else:
    print("employee not found")