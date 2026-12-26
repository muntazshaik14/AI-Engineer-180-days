# Given the product prices: 
# prices = {"Laptop": 55000, "Mouse": 500, "Keyboard": 1500} 
# Accept a product name and quantity from the user. 
# • Retrieve the product price safely. 
# • Calculate the total amount. 
# • Apply a 10% discount if the amount exceeds ₹5,000. 
# • Display "Product not available" for an invalid product name. 

prices = {"Laptop": 55000, "Mouse": 500, "Keyboard": 1500} 
name=input("enter product name:")
quantity=int(input("enter quantity:"))
price=prices.get(name)
if price is not None:
    total=price*quantity
    print(total)
    if total>5000:
          dis=10*total/100
          discount=total-dis
          print(discount)
    else:
        print("amount not exceeded")
else:
    print("not available")
   






