# • Convert the list into a set and display its length.
# • Create another set that preserves integers and floats as separate entries.
# • Remove duplicate entries of the same value and data type.
# • Display the final set and its length.
# • Preserve the original numeric values without converting them into strings.
data = [10, 10.0, 20, 20.0, 10, 20]
unique_set=set(data)
print(unique_set)
print(len(unique_set))
new_set={(type(x).__name__,x) for x in data}
print("new set values:")
print(new_set)
print(len(new_set))
