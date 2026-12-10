students = {
    "rahul":30,
    "khushi":50,
    "drashti":100
}

result = {value:key for key,value in students.items()}

print("original dictionarhy:",students)
print("inverted dictionary:",result)