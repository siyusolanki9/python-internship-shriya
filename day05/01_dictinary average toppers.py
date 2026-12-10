students = { 
    "Rahul":30,
    "Amit":50,
    "shriya":40,
    "nikhil":100,
    "raj":70
}

#calculate average
total = sum(students.values())
average = total / len(students)

#find toppers
toppers = max(students,key=students.get)

print("student marks:",students)
print("total marks:",total)
print("average marks:",average)
print("toppers :",toppers)
print("toppers marks:",students[toppers])