# Given the shopping cart:
# cart = ["Laptop", "Mouse", "Keyboard", "Mouse"]
# Perform the following operations:
# • Add "Monitor" at the end.
# • Insert "Headphones" at index 1.
# • Remove the first occurrence of "Mouse".
# • Remove the last product and display it separately.
# • Display the final cart and total number of products.
cart = ["Laptop", "Mouse", "Keyboard", "Mouse"]
cart.append("Monitor")
print(cart)
cart.insert(1,"Headphones")
cart.remove("Mouse")
print(cart.pop())
print(cart)
print(len(cart))
