import random

num = random .randint(1,20)

for i in range(5):
    guess = int(input("guess a number: "))

    if guess == num:
        print("correct ! you win")
        break

    elif guess > num:
        print("too high")
    else:
        print("too low")

else:
    print("game over!num was",num)                  