def is_prime(number):
    if number <= 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False

    return True
def find_primes(start, end):
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)

    return primes
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
result = find_primes(start, end)
print("Prime numbers:", result)
print("Total prime numbers:", len(result))