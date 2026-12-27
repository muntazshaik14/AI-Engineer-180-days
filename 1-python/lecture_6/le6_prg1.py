# Create a function calculate_salary(basic_salary, bonus_percent, deduction).
# • Calculate the bonus amount.
# • Calculate the gross salary.
# • Subtract the deduction.
# • Return the final salary.
# • Call the same function for three different employees.
def calculate_salary(basic_salary,bonus_percent,deduction):
    bonus=(basic_salary*bonus_percent)/100
    gross_salary=basic_salary+bonus
    final_salary=gross_salary-deduction
    return final_salary
print(calculate_salary(30000,10,2000))

