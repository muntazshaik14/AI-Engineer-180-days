# Create a function display_items(items, separator=" | ").
# The function should display all list elements on a single line using the given separator. Do not print an extra
# separator after the last element.
# skills = ["Python", "SQL", "Git", "Machine Learning"]
# Expected output:
# Python | SQL | Git | Machine Learning
# When called with a custom separator:
# Python -> SQL -> Git -> Machine Learning
def display_items(items,separator=" | "):
    for i in range(len(items)):
        if i <len(items)-1:
            print(items[i],end=separator)
        else:
            print(items[i],end="")
skills=["Python", "SQL", "Git", "Machine Learning"]
display_items(skills)
display_items(skills," -> ")