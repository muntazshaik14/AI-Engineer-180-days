# Given the marks:
# marks = [78, 92, 65, 88, 95, 72, 84]
# Perform the following operations:
# • Preserve the original marks.
# • Arrange the marks in descending order.
# • Display the top three scores.
# • Display the bottom three scores.
# • Display the highest and lowest scores.
# • Display the unchanged original list.
marks = [78, 92, 65, 88, 95, 72, 84]
print(marks)
originnal_marks=marks.copy()
marks.sort(reverse=True)
print("descending order:",marks)
print("top 3 scores",marks[:3])
print("bottom 3 scores",marks[-3:])
print("maximum marks:",max(marks))
print("minimum marks",min(marks))
print(originnal_marks)



