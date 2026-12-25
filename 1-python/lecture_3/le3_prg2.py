# Given the weekly sales data (Monday to Sunday):
# sales = [1200, 2500, 1800, 3200, 2100, 4500, 3800]
# Display the first day's sales, last day's sales, first three days' sales, last three days' sales and sales from Tuesday
# to Friday.
sales = [1200, 2500, 1800, 3200, 2100, 4500, 3800]
print("first day sales",sales[0])
print("last day sales",sales[-1])
print("first 3 days sales",sales[:3])
print("last 3 days sales",sales[-3:])
print("sales from tueday to friday:",sales[1:5])