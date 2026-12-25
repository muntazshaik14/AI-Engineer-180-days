# Write a program to check whether a list reads the same forward and backward.
# The original list must remain unchanged after checking.
num=[1,2,3,2,1]
original=num.copy()
original.reverse()
if num==original:
    print("palindrome")
else:
    print("not a palindrome")