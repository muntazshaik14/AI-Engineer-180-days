def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
# Calculate factorials
print("Factorial of 5:", factorial(5))
print("Factorial of 7:", factorial(7))
print("Factorial of 0:", factorial(0))
print("Factorial of -3:", factorial(-3))