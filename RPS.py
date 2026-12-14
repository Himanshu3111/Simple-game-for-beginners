import random

emoji = {'r' : '🛘', 'p' : '📃', 's' : '✂️'}
choices = ('r', 'p', 's')

while True:
    user_choice = input("Rock, Paper or Scissor? (r/p/s): ").lower()
    if user_choice not in choices:
        print("Invalid choice!")
        continue

    computer_choice = random.choice(choices)
    print(f"You chose {emoji[user_choice]}")
    print(f"Computer chose {emoji[computer_choice]}")

    if user_choice == computer_choice:
        print("Tie")
    elif (
        (user_choice == 'r', computer_choice == 's') or
        (user_choice == 's', computer_choice == 'p') or
        (user_choice == 'p', computer_choice == 'r')):
        print("You Win")
    else:
        print("Computer Win")

    should_continue = input("Continue? (y/n): ").lower()
    if should_continue == "n":
        break
