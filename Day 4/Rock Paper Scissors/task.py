import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

machineChoice = random.randint(0, 2)
userChoice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

if userChoice == 0:
    print(rock)
elif userChoice == 1:
    print(paper)
elif userChoice == 2:
    print(scissors)
else:
    print("Invalid choice")

print("Computer choice: \n")

print([rock, paper, scissors][machineChoice])

userHasWon = (userChoice == 0 and machineChoice == 2) or (userChoice == 2 and machineChoice == 1) or (userChoice == 1 and machineChoice == 0)
if userHasWon:
    print("You won")
elif machineChoice == userChoice:
    print("It's a draw!")
else:
    print("You lose")