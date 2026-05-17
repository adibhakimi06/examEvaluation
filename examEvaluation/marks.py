no = 0
num = int(input("Number of students: "))
students = []

while (num > 0):

    try:
        name = input("Name: ")

        # Check name
        if not name.replace(" ", "").isalpha():
            raise ValueError("Name must contain letters only.")

        marks = int(input("Marks: "))

        # Check positive marks
        if marks < 0:
            raise ValueError("Marks cannot be negative.")

    except ValueError as e:
        print("Error:", e)
        continue

    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "A-"
    elif marks >= 65:
        grade = "B+"
    elif marks >= 60:
        grade = "B"
    elif marks >= 55:
        grade = "B-"
    elif marks >= 50:
        grade = "C"
    elif marks >= 45:
        grade = "D"
    elif marks >= 40:
        grade = "E"
    else:
        grade = "F"

    students.append([name, marks, grade])

    no += 1

    if no == num:
        break

print("\nName | Marks | Grade")

for student in students:
    print(student[0], "|", student[1], "|", student[2])