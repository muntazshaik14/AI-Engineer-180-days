# • Skip negative values and None using continue.
# • Use pass as a placeholder for future zero-value processing, leaving zeros unchanged.
# • Store all valid values, including zeros, in a new list.
# • Calculate the number of rejected values.
# • Calculate the average of valid values.
data = [25, -10, 0, 45, None, 78, -5, 0, 92]
cleaned_data=[]
total=0
rejected=0
for i in data:
    if i is None:
        rejected+=1
        continue
    if  i<0:
        rejected+=1
        continue
    if i==0:
        pass
    cleaned_data.append(i)
    total += i
valid=len(cleaned_data)
avg=total/valid
print("Cleaned data:", cleaned_data)
print("Valid entries:", valid)
print("Rejected entries:", rejected)
print("Average:", avg)