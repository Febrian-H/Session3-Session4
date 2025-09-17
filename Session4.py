def make_student(name, scores):
    student = {
        "Name" : name,
        "Score" : scores
    }
    temp = 0
    for i in range(len(scores)):
        temp += scores[i]
        avg = temp / len(scores)
    
    student["Average"] = avg

    return student


def class_summary(students):
    highest = 0
    for i in range(len(students)):
        if students[i]["Average"] > highest:
            highest = students[i]["Average"]
            studentname = students[i]["Name"]
    return studentname, highest


student = []
student.append(make_student("John",[85,90,95]))
student.append(make_student("Sam",[100,85,90]))
student.append(make_student(scores=[95,100,85],name="Tim"))

topstudent = class_summary(student)


print(f'{topstudent[0]} is top student with an average score of {topstudent[1]:.1f}')