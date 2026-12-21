#Mp
print("===== STUDENT ACADEMIC PERFORMANCE SYSTEM =====")

students = []

def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"
def analyze_student(name, marks):
    total = sum(marks)
    average = total / len(marks)

    if min(marks) >= 35:
        status = "PASS"
    else:
        status = "FAIL"

    grade = calculate_grade(average)

    student = {
        "Name": name,
        "Marks": marks,
        "Total": total,
        "Average": average,
        "Grade": grade,
        "Status": status
    }

    return student


n = int(input("\nEnter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    marks = []

    subjects = ["Python", "Java", "Database", "Computer Networks", "Mathematics"]

    for subject in subjects:
        mark = int(input("Enter " + subject + " mark: "))

        while mark < 0 or mark > 100:
            print("Enter marks between 0 and 100.")
            mark = int(input("Enter " + subject + " mark: "))

        marks.append(mark)

    result = analyze_student(name, marks)
    students.append(result)


print("\n========== ACADEMIC PERFORMANCE REPORT ==========")

for student in students:
    print("\nStudent Name:", student["Name"])
    print("Subject Marks:", student["Marks"])
    print("Total Marks:", student["Total"], "/ 500")
    print("Average:", round(student["Average"], 2), "%")
    print("Grade:", student["Grade"])
    print("Result:", student["Status"])

print("\n========== CLASS SUMMARY ==========")

passed = 0
failed = 0

for student in students:
    if student["Status"] == "PASS":
        passed += 1
    else:
        failed += 1

print("Total Students:", len(students))
print("Passed Students:", passed)
print("Failed Students:", failed)

if students:
    class_average = sum(s["Average"] for s in students) / len(students)
    print("Class Average:", round(class_average, 2), "%")
