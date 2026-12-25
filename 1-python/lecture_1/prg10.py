# Accept the employee's name and basic salary from the user. Calculate:
# • HRA: 20% of basic salary.
# • DA: 10% of basic salary.
# • PF deduction: 12% of basic salary.
# • Gross salary.
# • Net salary.
# • Annual salary.
# Display the net salary in both integer and floating-point formats.
name=input("enter name:")
salary=int(input("enter salary:"))
hra=20*salary/100
print("HRA:",hra)
da=10*salary/100
print("DA:",da)
pf=12*salary/100
print("PF:",pf)
gs=salary+hra+da
print("Gross salary:",gs)
ns=gs-pf
print("Net Salary:",int(ns))
print("Net Salary:",float(ns))
A_s=ns*12
print("Annual Salary:",A_s)
