import random

score = 0

print("Welcome to the Number Pattern Game!")
print("Find the missing number in each pattern.")
print()

for i in range(5):
    start = random.randint(1, 10)
    step = random.randint(2, 5)

    numbers = []
    for j in range(5):
        numbers.append(start + step * j)

    hidden = random.randint(0, 4)
    correct = numbers[hidden]
    numbers[hidden] = "?"

    print("Question", i + 1)
    for n in numbers:
        print(n, end="  ")
    print()

    answer = int(input("Missing number: "))

    if answer == correct:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong! The answer is", correct)
    print()

print("Your score is", score, "out of 5")

if score == 5:
    print("Amazing! You are a genius!")
elif score >= 3:
    print("Good job!")
else:
    print("Keep practicing!")
