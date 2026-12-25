# Accept the account balance, PIN and withdrawal amount.
# Conditions:
# • Correct PIN is 1234.
# • Withdrawal amount must be positive.
# • Withdrawal amount must not exceed the balance.
# • Withdrawal amount must be a multiple of 100.
# If all conditions are satisfied, display the successful withdrawal message and remaining balance. Otherwise,
# display the appropriate error message.
balance=int(input("enter balance:"))
pin=int(input("enter pin:"))
withdraw_amount=int(input("enter amount:"))
if pin==1234:
    if withdraw_amount>0:
        if withdraw_amount<=balance:
            if withdraw_amount%100==0:
                balance=balance-withdraw_amount
                print("successfully withdrawn")
                print("remaining balance:",balance)
            else:
                print("amount must be multiple of 100")
        else:
            print("insufficient balance")
    else:
        print("withdraw amount is not positive")
else:
    print("invalid pin")