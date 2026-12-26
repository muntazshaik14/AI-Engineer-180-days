# customers = [101, 102, 103, 101, 104, 102, 105, 103]
# • Remove duplicate customer IDs.
# • Display the unique customer IDs.
# • Calculate the total number of duplicate entries.
# • Calculate the percentage of duplicate entries.
# • Add a new customer with ID 106.
# • Remove customer 104.
customers = [101, 102, 103, 101, 104, 102, 105, 103]
a=set(customers)
print("unique customers",a)
duplicate=len(customers)-len(a)
print(duplicate)
percentage=duplicate/len(customers)*100
print(percentage)
a.add(106)
a.remove(104)
print(a)

