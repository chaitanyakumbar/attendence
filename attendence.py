
classes_held = int(input("Enter total classes held: "))
classes_attended = int(input("Enter classes attended: "))

attendance_percentage = (classes_attended / classes_held) * 100

print(f"Attendance: {attendance_percentage:.2f}%")