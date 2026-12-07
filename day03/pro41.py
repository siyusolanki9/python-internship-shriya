a = input("Enter Email: ")

word = a.split()

for i in word:
    if "@" in i:
       print(i)      