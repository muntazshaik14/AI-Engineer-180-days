# Accept a product name and purchase quantity.
# • Check whether the product exists.
# • Check whether sufficient stock is available.
# • Calculate the purchase amount.
# • Reduce the available stock after a successful purchase.
# • Display the updated inventory.
inventory = {
"Laptop": {"price": 50000, "stock": 5},
"Mouse": {"price": 500, "stock": 20},
"Keyboard": {"price": 1500, "stock": 10}
}
name=input("enter product:")
quantity=int(input("enter quantity"))
product=inventory.get(name)
if product is not None:
    print("available")
    stock=product["stock"]
    if stock>=quantity:
        price=product["price"]*quantity
        print(price)

        product["stock"] = product["stock"] - quantity
        print(inventory)
    else:
        print("insufficient stock")    
else:
    print("product not available")