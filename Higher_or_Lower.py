import random

score = 0
current = random.randint(1, 13)

print("Welcome to Higher or Lower!")
print("Cards go from 1 to 13.")

while True:
    print()
    print("Your card is:", current)

    guess = input("Will the next card be higher or lower? (h / l / quit): ").lower()

    if guess == "quit":
        break

    if guess != "h" and guess != "l":
        print("Please type h, l, or quit.")
        continue

    next_card = random.randint(1, 13)
    print("Next card is:", next_card)

    if next_card == current:
        print("Same card! No points.")
    elif guess == "h" and next_card > current:
        print("Correct!")
        score = score + 1
    elif guess == "l" and next_card < current:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong! Game over.")
        break

    current = next_card

print()
print("Your final score:", score)
