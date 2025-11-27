import sys

# Expecting 5 subject marks + script name → total len = 6
if len(sys.argv) == 6:
    script_name = sys.argv[0]
    subject1 = int(sys.argv[1])
    subject2 = int(sys.argv[2])
    subject3 = int(sys.argv[3])
    subject4 = int(sys.argv[4])
    subject5 = int(sys.argv[5])
    print("User provided input values")
else:
    # Default values
    script_name = sys.argv[0]
    subject1 = 100
    subject2 = 29
    subject3 = 30
    subject4 = 45
    subject5 = 50
    print("Default values used")

# Calculate average
average = (subject1 + subject2 + subject3 + subject4 + subject5) / 5

# Grade logic
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Average Marks:", average)
print("Grade:", grade)
