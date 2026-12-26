# Accept a password from the user.
# • Count uppercase letters.
# • Count lowercase letters.
# • Count numerical digits.
# • Count special characters.
# • Display "Strong Password" if it contains at least eight characters and one character from each category.
# Otherwise, display "Weak Password".
pw=input("enter a password:")
upper=0
lower=0
digits=0
special=0
for ch in pw:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1 
    else:
        special += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Numerical digits:", digits)
print("Special characters:", special)
if len(pw)>=8 and upper>=1 and lower>=1 and digits>=1 and special>=1:
    print("stromng pw")
else:
    print("weak pw")
