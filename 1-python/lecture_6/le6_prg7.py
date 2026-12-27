def number_pattern(n):
    if n == 1:
        print(1, end=" ")
        return
    print(n, end=" ")
    number_pattern(n - 1)
    print(n, end=" ")
n = int(input("Enter a number: "))
number_pattern(n)