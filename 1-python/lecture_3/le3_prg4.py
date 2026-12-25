# Given the customer queue:
# queue = ["Ravi", "Kiran", "Arjun", "Sai"]
# A new customer named Muntaz joins the queue. A priority customer named Rahul joins at the beginning.
# Serve the first customer, remove Arjun because he cancelled his appointment, and display the remaining
# customers.
queue = ["Ravi", "Kiran", "Arjun", "Sai"]
queue.append("Muntaz")
print(queue)
queue.insert(0,"Rahul")
print(queue)
queue.pop(0)
print(queue)
queue.remove("Arjun")
print(queue)
