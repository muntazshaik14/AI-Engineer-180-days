# Given the product code ELE20260045, extract and display:
# • Category: ELE
# • Manufacturing year: 2026
# • Product ID: 0045
# • First character: E
# • Last character: 5
code="ELE20260045"
print("category",code[:3])
print("manufacturing",code[3:7])
print("product id",code[-4:])
print("first character",code[0])
print("last character",code[-1])