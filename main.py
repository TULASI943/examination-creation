
# Examination Result and Grace-Mark Validation

student_name = input("Enter student name: ")

subjects = ["Python", "Mathematics", "English",
            "Computer Science", "Electronics"]

marks = []

# Accept marks from the student
for subject in subjects:
    while True:
        mark = int(input("Enter marks in " + subject + ": "))

        if mark >= 0 and mark <= 100:
            marks.append(mark)
            break
        else:
            print("Invalid marks! Enter marks between 0 and 100.")

# Display original marks
print("\nOriginal Marks:", marks)

pass_mark = 35
grace_limit = 5

# Find failed subjects
failed_subjects = []

for i in range(len(marks)):
    if marks[i] < pass_mark:
        failed_subjects.append(i)

grace_given = 0

# Apply grace marks only if exactly one subject is failed
if len(failed_subjects) == 1:
    index = failed_subjects[0]
    shortage = pass_mark - marks[index]

    if shortage <= grace_limit:
        marks[index] = marks[index] + shortage
        grace_given = shortage
        print("\nGrace marks applied:", grace_given)

# Calculate total and percentage
total = 0

for mark in marks:
    total = total + mark

maximum_marks = 500
percentage = (total / maximum_marks) * 100

# Display final marks
print("\n------ EXAMINATION RESULT ------")
print("Student Name:", student_name)

for i in range(len(subjects)):
    print(subjects[i], ":", marks[i])

print("Total Marks:", total, "/", maximum_marks)
print("Percentage:", round(percentage, 2), "%")
print("Grace Marks:", grace_given)

# Check final result and classification
if len(failed_subjects) == 1 and grace_given > 0:
    failed_subjects = []

if len(failed_subjects) > 0:
    print("Final Result: FAIL")
    print("Classification: Not Eligible")

else:
    print("Final Result: PASS")

    if percentage >= 75:
        print("Classification: DISTINCTION")
    elif percentage >= 60:
        print("Classification: FIRST CLASS")
    elif percentage >= 50:
        print("Classification: SECOND CLASS")
    else:
        print("Classification: THIRD CLASS")

print("--------------------------------")
