from datetime import datetime

books = {
    "python": True,
    "java": True,
    "c++": True
}

issued = {}

while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Show Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\nAvailable Books:")
        for b in books:
            status = "Available" if books[b] else "Issued"
            print(b, "-", status)

    elif choice == "2":
        book = input("Enter book name: ").lower()

        if book in books and books[book]:
            student = input("Enter student name: ")
            days = int(input("For how many days: "))

            books[book] = False
            issued[book] = {
                "student": student,
                "date": datetime.now(),
                "days": days
            }

            print("Book issued successfully")

        else:
            print("Book not available")

    elif choice == "3":
        book = input("Enter book name: ").lower()

        if book in issued:
            data = issued[book]
            issue_date = data["date"]
            allowed_days = data["days"]

            today = datetime.now()
            diff = (today - issue_date).days

            fine = 0

            if diff > allowed_days:
                extra = diff - allowed_days
                fine = extra * 10

            books[book] = True
            del issued[book]

            print(f"Book returned. Fine = ₹{fine}")

        else:
            print("Invalid return")

    elif choice == "4":
        break