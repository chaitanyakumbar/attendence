
classes_held = int(input("Classes Held: "))
classes_attended = int(input("Classes Attended: "))

attendance_percentage = (classes_attended / classes_held) * 100

if attendance_percentage >= 75:
    status = "Eligible for exams"
else:
    status = "Not Eligible for exams"

print(f"Attendance: {attendance_percentage:.2f}%")
print(f"Status: {status}")