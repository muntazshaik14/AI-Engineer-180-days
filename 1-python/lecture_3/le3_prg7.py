# Given the attendance record:
# attendance = ("P", "A", "P", "P", "A", "P", "P")
# Here, P represents Present and A represents Absent.
# Calculate and display:
# • Total working days.
# • Number of present days.
# • Number of absent days.
# • Attendance percentage.
# • First absent day's position (day number, counting from 1).
# • Eligibility based on a minimum attendance of 75%.
attendance = ("P", "A", "P", "P", "A", "P", "P")
print("working days:",len(attendance))
present_days=attendance.count("P")
print("present days:",present_days)
absent_days=attendance.count("A")
print("absent days:",absent_days)
percentage=(present_days/7)*100
print("persentage:",percentage)
print("first absent days:",attendance.index("A")+1)
if percentage>=75:
    print("eligibble")
else:
    print("not eligible")

