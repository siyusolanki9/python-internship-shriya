def sum_digits(n):
    total = 0

    while n > 0:
        digit = n % 10
        total = total + digit
        n = n // 10

    return total

num = int(input("Enter number: "))
print("Sum:", sum_digits(num))