import random

total = 0

print("Welcome to Race to 10!")
print("Each turn, add 1, 2, or 3 to the total.")
print("The player who reaches 10 wins!")

while True:
    # Player turn
    print()
    print("Total now:", total)
    choice = input("Your turn. Add 1, 2, or 3: ")

    if choice not in ["1", "2", "3"]:
        print("Please choose 1, 2, or 3.")
        continue

    total = total + int(choice)
    print("Total is now:", total)

    if total >= 10:
        print("You reached 10. You win!")
        break

    # Computer turn
    move = random.randint(1, 3)
    print("Computer adds:", move)
    total = total + move
    print("Total is now:", total)

    if total >= 10:
        print("Computer reached 10. Computer wins!")
        break
