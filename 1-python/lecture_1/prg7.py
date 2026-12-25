# A student is eligible for placement when:
# • CGPA is at least 7.5.
# • Attendance is at least 75%.
# • Backlogs are equal to zero.
# • The student is not suspended.
# Print the eligibility result as True or False.
cgpa=8.0
attendance=65
backlogs=0
is_suspended=False
result=(cgpa>=8.0) and (attendance>=75) and (backlogs==0) and (is_suspended==False)
print("is eligible:",result)
