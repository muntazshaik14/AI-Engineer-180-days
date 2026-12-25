#Accept a 10-digit mobile number as a string. Hide the first six digits and display only the last four digits.
mobile_num=(input("enter mobile no:"))
a=mobile_num[-4:]
print(a)
print("xxxxxx"+a)