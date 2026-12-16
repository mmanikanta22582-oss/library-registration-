import register


while True:
    print("Welcome to the Member Registration System")
    print("1. Register a new member")
    print("2. View all members")
    print("3. Exit")

    choice = input("Please enter your choice (1-3): ")

    if choice == '1':
        register.register_member()
    elif choice == '2':
        register.view_members()
    elif choice == '3':
        print("Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
