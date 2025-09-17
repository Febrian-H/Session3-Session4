student = [
    ("Ben",19,10),
    ("John",20,7),
    ("Sam",21,8),
    ("Bob",23,2),
]

classroom = {
    "students" : student
}

def sort():
    for i in range(len(student)):
            for j in range(len(student)-1):
                if student[j][2] < student[j+1][2]:
                    temp = student[j]
                    student[j] = student[j+1]
                    student[j+1] = temp


student.append(("Tim",22,12))


student.remove(("John",20,7))


highest = 0
for i in range(len(student)):
     if student[i][2] > highest:
          highest = student[i][2]
          temp = i
          
print(f'Highest score is {student[temp]}')

sort()

print(classroom)