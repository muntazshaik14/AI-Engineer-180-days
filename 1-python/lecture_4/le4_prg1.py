employee={
    "name":"muntaz",
    "id":101,
    "salary":50000,
    "skills":["python","dl","ai","sql"],
    "experience":3
}
print(employee.get("name"))
print(employee.get("skills"))
sal=employee["salary"]*20/100
total_sal=employee["salary"]+sal
print(total_sal)
employee["department"]="aiml"
print(employee)
employee["skills"].append("machine learning")
print(employee)
print(len(employee))


