# Accept an email address from the user and perform the following operations:
# • Check whether it ends with @gmail.com.
# • Count the occurrences of @.
# • Find the index of @.
# • Extract the username before @.
email=input("enter email:")
print(email.endswith("@gmail.com"))
print(email.count("@"))
position=email.find("@")
print(position)
print(email[:position])
