# Accept a positive integer n from the user. Using a while loop:
# • Find all even and odd numbers from 1 to n.
# • Count the even and odd numbers separately.
# • Calculate the sum of even and odd numbers separately.
# • Display the final results.
n=int(input("enter a number:"))
i=2
j=1
even=0
odd=0
even_sum=0
odd_sum=0
while i<=n:
    print(i)
    even=even+1
    even_sum+=i
    i=i+2
while j<=n:
    print(j)
    odd=odd+1
    odd_sum+=j
    j=j+2
print("even count:",even)
print("odd count:",odd)
print("even sum:",even_sum)
print("odd sum",odd_sum)


