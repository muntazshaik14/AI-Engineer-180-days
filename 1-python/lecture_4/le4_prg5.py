# Perform the following operations:
# • Display all employee names as a list.
# • Display all salaries as a list.
# • Display all employee-salary pairs.
# • Access the first employee-salary pair separately.
# • Update Ravi's salary to ₹40,000.
# • Add two new employees using a single method.
# • Display the total number of employees.
employees = {
    "Ravi": 35000,
    "Arjun": 45000,
    "Priya": 50000
}
print(employees.keys())
print(employees.values())
print(employees.items())
print(list(employees.items())[0])
employees["Ravi"]=40000
employees.update({"muntaz":50000,"lokesh":50000})
print(len(employees))
print(employees)
