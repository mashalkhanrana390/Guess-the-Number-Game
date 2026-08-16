import random

target = random.randint(1, 100)

while True:
    userchoice = input("Guess the target or Quit(Q): ")

    if userchoice.lower() == "q":
        break

    userchoice = int(userchoice)

    if userchoice == target:
        print("Congratulations! You guessed the target!")
        break
    elif userchoice < target:
        print("Your number was too small. Take a bigger guess.")
    else:
        print("Your number was too big. Take a smaller guess.")

print("------ GAME OVER ------")