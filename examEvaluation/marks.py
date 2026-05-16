no = 0
num = int(input("Number of students:"))
students =[]

while(True):

    #num = int(input("Number of students:"))
    name = input("Name: ")
    marks = int(input("Marks: "))

    if (marks>=90):
        grade = "A+"
    elif (marks>=80):
        grade = "A"
    elif (marks>=70):
        grade = "A-"
    elif (marks>=65):
        grade = "B+"
    elif (marks>=60):
        grade = "B"
    elif (marks>=55):
        grade = "B-"
    elif (marks>=50):
        grade = "C"
    elif (marks>=45):
        grade = "D"
    elif (marks>=40):
        grade = "E"
#   elif (marks<=39):
#        print(name, "F")
    else: grade = "F"

    #print(name, " | Grade: ", grade , " | Marks: ", marks)

    students.append([name, marks, grade])

    no +=1
    if (no==num):
        break

print("\nName | Marks | Grade")

for student in students:
    print(student[0], " | ", student[1], " | ", student[2])