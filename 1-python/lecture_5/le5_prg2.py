# Accept a positive integer from the user.
# • Reverse the number.
# • Count the total number of digits.
# • Calculate the sum of its digits.
# • Check whether the original number is a palindrome.
# Example input: 12321
n=int(input("enter integer:"))
original_num=n
reverse=0
count=0
sum=0
i=0
while n>0:
    r=n%10
    reverse=reverse*10+r
    count+=1
    sum+=r
    n=n//10
print("Reversed number:", reverse)
print("Total digits:", count)
print("Sum of digits:", sum)
if original_num == reverse:
    print("Palindrom")
else:
    print("not Palindrom")
