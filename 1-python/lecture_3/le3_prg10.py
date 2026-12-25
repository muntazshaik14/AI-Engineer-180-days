# Given the dataset:
# dataset = [25, 40, -1, 35, 25, 50, -1, 60]
# Here, -1 represents an invalid data entry.
# Perform the following operations:
# • Preserve the original dataset.
# • Count the invalid entries.
# • Calculate the percentage of invalid data.
# • Remove both invalid entries from the copied dataset.
# • Arrange the cleaned dataset in ascending order.
# • Display the three highest valid values.
# • Display "Poor Quality" if invalid data exceeds 20%; otherwise, display "Good Quality".
dataset=[25,40,-1,35,25,50,-1,60]
copy=dataset.copy()
print("invalid entries:",dataset.count(-1))
percentage=dataset.count(-1)/len(dataset)*100
print("percentage:",percentage)
copy.remove(-1)
copy.remove(-1)
print(copy)
copy.sort()
print(copy)
print(copy[-3:])
if percentage<=20:
    print("good quality")
else:
    print("poor quality")
print("original dataset",dataset)
