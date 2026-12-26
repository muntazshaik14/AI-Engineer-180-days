# The correct ATM PIN is 4321.
# • Allow the user a maximum of three attempts.
# • Stop the loop immediately when the correct PIN is entered.
# • Display the remaining attempts after each incorrect entry.
# • Display "Account locked" if all attempts fail.
# • Display "Access granted" for a successful attempt.
correct_pin=4321
attempts=0
while attempts<3:
    pin=int(input("enter atm pin:"))
    if pin==correct_pin:
        print("access granted")
        break
    else:
        attempts+=1
        remaining=3-attempts
        print("incorrect pin")
        print("remaining attempts:",remaining)
else:
    print("account blocked")