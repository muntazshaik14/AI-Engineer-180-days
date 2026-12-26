# Accept a starting number and an ending number from the user.
# • Display all numbers divisible by both 3 and 5 within the given range.
# • Calculate their total count.
# • Calculate their sum.
# • Display those numbers in reverse order.
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
numbers=[]
for i in range(start,end+1):
    if i%3==0 and i%5==0:
        numbers.append(i)
print("Matching numbers:", numbers)
print("Total count:", len(numbers))
print("Total sum:", sum(numbers))
print("Reverse order:", numbers[::-1])