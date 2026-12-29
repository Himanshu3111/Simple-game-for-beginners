import random

states = {
    "Maharashtra": "mumbai",
    "Rajasthan": "jaipur",
    "Gujarat": "gandhinagar",
    "Punjab": "chandigarh",
    "Tamil Nadu": "chennai",
    "Kerala": "thiruvananthapuram",
    "Madhya Pradesh": "bhopal",
    "Uttar Pradesh": "lucknow",
    "West Bengal": "kolkata",
    "Karnataka": "bengaluru",
}

score = 0
lives = 3

print("Welcome to Guess the Capital!")
print("You have 3 lives.")

while lives > 0:
    print()
    state = random.choice(list(states))
    answer = input("What is the capital of " + state + "? ").lower()

    if answer == states[state]:
        print("Correct!")
        score = score + 1
    else:
        lives = lives - 1
        print("Wrong! The answer is", states[state])
        print("Lives left:", lives)

print()
print("Game over! Your score:", score)
