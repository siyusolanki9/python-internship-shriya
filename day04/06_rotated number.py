a = list(map(int,input("Enter a list:").split()))

n = 2

b = a[n:] + a[:n]

print("Rotated Lists=",b)