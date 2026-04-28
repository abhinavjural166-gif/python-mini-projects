balance = 1000
transactions = []

while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amt = int(input("Enter amount: "))
        balance += amt
        transactions.append(f"Deposited {amt}")

    elif choice == "3":
        amt = int(input("Enter amount: "))
        if amt <= balance:
            balance -= amt
            transactions.append(f"Withdrew {amt}")
        else:
            print("Insufficient balance")

    elif choice == "4":
        print("Transactions:")
        for t in transactions:
            print(t)

    elif choice == "5":
        break