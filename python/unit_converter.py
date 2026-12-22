#unit converter(km<-->miles)
distance=float(input("distance="))
unit=input("unit=")
if unit=='km':
    miles=distance*0.621371
    print(round(miles,2))
elif unit=='miles':
    kilometer=distance/0.621371
    print(round(kilometer,2))
else:
    print("invallid")
    