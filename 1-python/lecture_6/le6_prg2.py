# • calculate_average(marks) – returns the average marks.
# • calculate_grade(average) – returns the corresponding grade.
# Grading rules: A (90 and above), B (75 to below 90), C (60 to below 75), D (40 to below 60), Fail (below 40).
# Pass the result of the first function to the second function.
def calculate_avg(marks):
    total=0
    for i in marks:
        total += i
    average=total/len(marks)
    return average
marks=[99,88,77,66,99]
def calculate_grade(average):
    if average>=90:
        return "A"
    elif average>=75:
        return "B"  
    elif average>=60:
        return "C"
    elif average>=40:
        return "D"
    else:
        return "fail"
average=calculate_avg(marks)
grade=calculate_grade(average)
print("average:",average)
print("grade",grade)