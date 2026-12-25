# Accept the number of electricity units consumed (a whole number) and calculate the bill according to these
# flat-rate rules:
# Units consumed Rate per unit
# 0–100 ₹3
# 101–200 ₹5
# 201–300 ₹7
# Above 300 ₹10
# Add a fixed charge of ₹100 and display the final bill. Reject negative units.
units=int(input("enter units:"))
if units<0:
    print("invalid units")
elif units<=100:
    print("rate per unit:",(units*3)+100)
elif units<=200:
    print("rate per unit:",(units*5)+100)
elif units<=300:
    print("rate per unit:",(units*7)+100)
else:
    print("rate per unit:",(units*10)+100)


