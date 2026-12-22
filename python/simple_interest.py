#simple interest calculator
p=float(input("enter price:"))
r=float(input("enter rate:"))
t=float(input("enter year:"))
si=(p*r*t)/100
amount=p+si
print("simple interest:",si)
print("Amount:",amount)