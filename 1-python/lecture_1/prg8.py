# A student qualifies if their marks are above 90 or family income is below ₹2,00,000. However, their attendance
# must be at least 80%.
marks=90
income=150000
attendance=80
result=((marks>90) or (income<200000)) and (attendance>=80)
print("eligibility:",result)