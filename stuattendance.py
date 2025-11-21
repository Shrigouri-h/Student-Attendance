import sys

if len(sys.argv) == 3:
    script_name = sys.argv[0]
    stu_attendance = float(sys.argv[1])
    total_classes = int(sys.argv[2])
    print("User provided attendance details:")
else:
    script_name = sys.argv[0]
    stu_attendance = 70.0
    total_classes = 100
    print("No input given - using default values:")

# Check eligibility
if stu_attendance >= 75:
    result = "Eligible to write exam"
else:
    result = "Not eligible to write exam"

print("Script Name:", script_name)
print("Attendance Percentage:", stu_attendance)
print("Total Classes:", total_classes)
print("Eligibility Status:", result)
