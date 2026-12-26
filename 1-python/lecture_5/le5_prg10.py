# Accept a non-negative integer n from the user.
# Using loops, calculate:
# • Sum of natural numbers from 1 to n.
# • Sum of squares from 1 to n.
# • Sum of cubes from 1 to n.
# • Factorial of n.
n = int(input("Enter a non-negative integer: "))
sum_numbers=0
sum_squares=0
sum_cubes=0
factorial=1
for i in range(1,n+1):
    sum_numbers +=i
    sum_squares+=i**2
    sum_cubes+=i**3
    factorial*=i
print("Sum of numbers:", sum_numbers)
print("Sum of squares:", sum_squares)
print("Sum of cubes:", sum_cubes)
print("Factorial:", factorial)