import random

while True:
    print("\n--- GAME MENU ---")
    print("1. Stone Paper Scissors")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        options = ["stone", "paper", "scissors"]

        user = input("Enter stone/paper/scissors: ").lower()
        comp = random.choice(options)

        print("Computer chose:", comp)

        if user == comp:
            print("Draw")
        elif (user == "stone" and comp == "scissors") or \
             (user == "paper" and comp == "stone") or \
             (user == "scissors" and comp == "paper"):
            print("You Win")
        else:
            print("You Lose")

    elif choice == "2":
        break