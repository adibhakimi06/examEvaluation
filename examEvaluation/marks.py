students = []

# Number of students validation
while True:
    try:
        num = int(input("Number of students: "))

        if num <= 0:
            print("Please enter a positive integer.")
            continue

        break

    except ValueError:
        print("Invalid input. Please enter integers only.")


no = 0

while True:

    # Name validation
    while True:

        name = input("Name: ")

        if name.replace(" ", "").isalpha():
            break

        print("Invalid name. Use letters only.")

    # Marks validation
    while True:

        try:
            marks = int(input("Marks: "))

            if marks < 0:
                print("Marks cannot be negative.")
                continue

            break

        except ValueError:
            print("Invalid input. Enter integer numbers only.")

    # Grade system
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


print("\n===== SUMMARY =====")
print("Name | Marks | Grade")

for student in students:
    print(student[0], "|", student[1], "|", student[2])