import random

score = 0

print("Welcome to the Maths Quiz!")
print()

for i in range(5):
    a = random.randint(1, 10)
    b = random.randint(1, 10)

    answer = int(input(str(a) + " + " + str(b) + " = "))

    if answer == a + b:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong! The answer is", a + b)

print()
print("Your score is", score, "out of 5")
