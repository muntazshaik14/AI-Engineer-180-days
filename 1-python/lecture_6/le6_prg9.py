def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)
def count_digits(n):
    if n == 0:
        return 0
    return 1 + count_digits(n // 10)
# Main program
n = int(input("Enter a number: "))
print("Sum of digits:", sum_digits(n))
print("Total digits:", count_digits(n))