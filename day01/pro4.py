# Program to Calculate Simple Interest

p = float(input("Enter Principal Amount: "))
r = float(input("Enter Rate of Interest: "))
t = float(input("Enter Time in Years: "))

si = (p * r * t) / 100

print(f"Simple Interest: ₹{si:.2f}")

total = p + si
print(f"Total Amount: ₹{total:.2f}") 