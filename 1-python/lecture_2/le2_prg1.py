# Accept the employee's first name, last name and employee ID from the user.
# • Combine them to generate a username.
# • Display the full name.
# • Display the username length.
first_name=input("enter first name:")
last_name=input("enter last name:")
employee_id=int(input("enter id:"))
id=str(employee_id)
fullname=(first_name)+"_"+(last_name)+"_"+(id)
print("username:",fullname)
print("length:",len(fullname))