# A customer purchases 3 shirts at ₹800 each and 2 jeans at ₹1,200 each.
# Calculate the subtotal, 10% discount, 18% GST after discount and final payable amount.
s1=800
s2=800
s3=800
j1=1200
j2=1200
sum=s1+s2+s3+j1+j2
print("total:",sum)
discount=10*sum/100
print("discount:",discount)
discount_price=sum-discount
gst=discount_price*18/100
print("gst:",gst)
amount=discount_price + gst
print("payable amount:",amount)