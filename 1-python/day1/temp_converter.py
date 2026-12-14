#Write a Python program to convert temperature from Celsius to Fahrenheit and Fahrenheit to Celsius.
temp=int(input("enter temp in celcius: "))
fahrenheit=(temp*9/5)+32
print("temp in fahrenheit: ",fahrenheit)
temp2=int(input("enter temp in fahrenheit: "))
celcius=(temp2-32)*5/9
print("temp in celcius: ",celcius)
