# Create a function calculate_bill(price, quantity, discount=0, tax=18).
# • Calculate the total product price.
# • Apply the discount.
# • Calculate tax on the discounted amount.
# • Return the final payable amount.
# • Test with default and custom arguments.
def calculate_bill(price,quantity,discount=0,tax=18):
    amount=price*quantity
    discount_amount=amount*discount/100
    discount_price=amount-discount_amount
    tax=discount_price*tax/100
    total=discount_price+tax
    return total
print(calculate_bill(500,2))
print(calculate_bill(500,2,10,5))
