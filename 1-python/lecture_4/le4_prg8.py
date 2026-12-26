# Start with an empty set.
# • Accept three candidate names from the user.
# • Add them to the set.
# • Add the first candidate again and check the total count.
# • Remove one arbitrary candidate and display their name.
# • Display the remaining candidates.
# • Clear the set after the interview session ends.
# • Display the final candidate count.
candidates=set()
n1=input("enter name1:")
n2=input("enter name2:")
n3=input("enter name3:")
candidates.add(n1)
candidates.add(n2)
candidates.add(n3)
print(candidates)
candidates.add(n1)
print(len(candidates))
remove=candidates.pop()
print("removed candidate:",remove)
print("remaining candidates:",candidates)
candidates.clear()
print("final count of candidates:",len(candidates))