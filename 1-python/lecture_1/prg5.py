# Start with a balance of ₹10,000. Deposit ₹5,000, withdraw ₹2,500, add 5% interest and deduct ₹100 as
# maintenance charges. Display the updated balance after each transaction.
balance=10000
deposit=balance+5000
print("total ammount after deposit:",deposit)
withdraw=deposit-2500
print("after withdraw total money:",withdraw)
interest=withdraw*5/100
updated_balance=withdraw+interest
print("interest:",updated_balance)
charges=updated_balance-100
print("total amount:",charges)