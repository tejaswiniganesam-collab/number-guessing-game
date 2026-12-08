import random

secret_number = random.randint(1,100)

attempts = 0

# choose your difficultly levels
# easy ( 1- 50)
# medium ( 1- 100)
# hard ( 1- 200)
difficulty_level = input("choose a difficulty level(easy,medium,hard):")

if difficulty_level == "easy":
    secret_number = random.randint(1,50)
    max_number = 50
elif difficulty_level == "medium":
        secret_number = random.randint(1,100)
        max_number = 100
elif difficulty_level == "hard":
        secret_number = random.randint(1,500)
        max_number = 500

while True:
        
        guess = int(input(f"please enter a number between 1 to {max_number}: "))
        attempts += 1

        if secret_number == guess:
              print("you guessed right")
              print("congratulations you guessed the number in", attempts, "attempts")
              break
        
        elif secret_number > guess:
              print("too low")
        elif secret_number < guess:
            print("too high")

        






























