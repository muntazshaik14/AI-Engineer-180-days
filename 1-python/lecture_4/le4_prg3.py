# • Display the Python marks.
# • Update SQL marks to 88.
# • Add English marks as 80.
# • Calculate total marks and percentage (each subject is out of 100).
#• Assign grade A if the percentage is at least 80; otherwise, grade B.
student = {
    "name": "Rahul",
    "marks":{
        "python": 85,
        "sqL": 78,
        "maths": 92
    }
}
print(student["marks"]["python"])
student["marks"]["sql"]=88
print(student)
student["marks"]["english"]=80
print(student)
total=85+88+92+80
print(total)
percentage=total/400*100
print(percentage)
if percentage>=80:
    print("A")
else:
    print("B")