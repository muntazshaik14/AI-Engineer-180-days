# Given the customer ratings:
# ratings = (5, 4, 3, 5, 2, 5, 4, 1, 5, 4)
# Display the following:
# • Total number of ratings.
# • Number of five-star ratings.
# • Number of one-star ratings.
# • Percentage of five-star ratings.
# • First occurrence of a five-star rating.
# • Last three ratings.
# Classify the product as "Highly Recommended" if at least 40% of customers gave five stars. Otherwise, display
# "Needs Improvement".
rating = (5, 4, 3, 5, 2, 5, 4, 1, 5, 4)
print("total",len(rating))
print(rating.count(5))
print(rating.count(1))
percentage=(rating.count(5))/10*100
print("percentage of 5 star:",((rating.count(5))/10)*100)
print(rating.index(5))
print("last 3 ratings:",rating[-3:])
if percentage>=40:
    print("Highly recommended")
else:
    print("Needs improvement")

