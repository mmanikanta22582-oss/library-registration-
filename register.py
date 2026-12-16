import os
import re


def register_member():
    member_id = input("Enter Member_ID: ").strip()
    if not re.match(r"^LIB\d{4}$", member_id):
        print("Invalid Member_ID format. It should start with 'LIB' followed by 4 digits.")
        return

    name = input("Enter Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    role = input("Enter Role: ").strip().lower()
    if role not in ["student", "staff"]:
        print("Invalid Role. It should be either 'Student' or 'Staff'.")
        return

    file_is_empty = not os.path.exists("library.txt") or os.path.getsize("library.txt") == 0

    with open("library.txt", "a") as file:
        if file_is_empty:
            file.write(f"{'Member_ID':<12} | {'Name':<20} | {'Role':<10}\n")
            file.write("-" * 48 + "\n")
        file.write(f"{member_id:<12} | {name:<20} | {role:<10}\n")

    print("Member registered successfully!")


def view_members():
    try:
        with open("library.txt", "r") as file:
            content = file.read()
            if not content.strip():
                print("No members found.")
                return
            print(content)
    except FileNotFoundError:
        print("No members found. The library.txt file does not exist.")
