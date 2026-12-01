import random
import time

print("Welcome to the Memory Game!")

score = 0
length = 3

while True:
    number = ""
    for i in range(length):
        number = number + str(random.randint(0, 9))

    print()
    print("Remember this number:", number)
    time.sleep(2)

    print("\n" * 30)

    answer = input("Type the number you saw: ")

    if answer == number:
        print("Correct!")
        score = score + 1
        length = length + 1
    else:
        print("Wrong! The number was", number)
        print("Your final score:", score)
        break
