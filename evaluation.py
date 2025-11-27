import sys
if len(sys.argv)==6:
    script_name = sys.argv[0]
    subject1 = sys.argv[1]
    subject2 = sys.argv[2]
    subject3 = sys.argv[3]
    subject4 = sys.argv[4]
    print("user provided input value")
else:
    script_name = sys.argv[0]
    subject1 = "100"
    subject2 = "29"
    subject3 = "30"
    subject4 = "45"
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
    
    
