import random

number = random.randint(1, 100)
i = 0
while (True):

    i = i + 1

    if ( i > 7):
        print("Your attempts are complete try again later:)")
        break

    else:
        a = int(input("Enter your guess: "))

        if (a > number):
            print("Too high")

        elif (a < number):
            print("Too low")

        elif (a == number):
            print("correct guess")
            print("You did it in", i, "tries")
            break
