title = input("Enter Meta title: ")
desc = input("Enter Meta Description: ")

print("Title count:",len(title))
print("Description count:",len(desc))

if len(title) > 60:
    print("title is too long")

elif len(title) < 30:   
    print("title is too short")

if len(desc) > 160:
    print("desc is too long")

elif len(desc) < 70:   
    print("desc is too short")
