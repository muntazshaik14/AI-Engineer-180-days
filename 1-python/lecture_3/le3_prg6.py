# Given the following list:
# numbers = [45, 89, 23, 89, 67, 89]
# Find the second-largest distinct number without using loops, sets or max().
# Your program should also handle cases where the list contains only one distinct value.
numbers = [45, 89, 23, 89, 67, 89]
numbers.sort()
print(numbers)
largest_number=numbers[-1]
print("largest number:",largest_number)
count=numbers.count(largest_number)
print(count)
if count==len(numbers):
    print("no second largest")
else:
    print(numbers[-count-1])
