numbers = [12, 7, 18, 5, 24, 9]
def print_list(numbers, index=0):
    if index == len(numbers):
        return
    print(numbers[index], end=" ")
    print_list(numbers, index + 1)
def sum_list(numbers, index=0):
    if index == len(numbers):
        return 0
    return numbers[index] + sum_list(numbers, index + 1)
def count_even(numbers, index=0):
    if index == len(numbers):
        return 0
    if numbers[index] % 2 == 0:
        return 1 + count_even(numbers, index + 1)
    return count_even(numbers, index + 1)
print("Elements:", end=" ")
print_list(numbers)
print("\nTotal sum:", sum_list(numbers))
print("Even numbers count:", count_even(numbers))