a = list(map(int,input("enter a numbers:").split()))

a = list(set(a))
a.sort()

print(" second largest number=",a[-2])