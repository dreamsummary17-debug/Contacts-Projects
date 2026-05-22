# contact_book.py
# Command-Line Contact Book Application

FILE_NAME = "contacts.txt"


def add_contact():
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    if not name or not phone or not email:
        print("All fields are required!\n")
        return

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print("Contact added successfully!\n")


def view_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

        if not contacts:
            print("No contacts found.\n")
            return

        print("\n===== Contact List =====")

        for index, contact in enumerate(contacts, start=1):
            data = contact.strip().split(",")

            # Skip invalid lines
            if len(data) != 3:
                continue

            name, phone, email = data

            print(f"{index}. Name : {name}")
            print(f"   Phone: {phone}")
            print(f"   Email: {email}")
            print("-" * 30)

    except FileNotFoundError:
        print("No contacts file found.\n")


def search_contact():
    search_name = input("Enter name to search: ").strip().lower()

    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

        found = False

        for contact in contacts:
            data = contact.strip().split(",")

            if len(data) != 3:
                continue

            name, phone, email = data

            if search_name in name.lower():
                print("\nContact Found:")
                print(f"Name : {name}")
                print(f"Phone: {phone}")
                print(f"Email: {email}")
                print("-" * 30)
                found = True

        if not found:
            print("No matching contact found.\n")

    except FileNotFoundError:
        print("No contacts file found.\n")


def delete_contact():
    delete_name = input("Enter contact name to delete: ").strip().lower()

    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

        updated_contacts = []
        found = False

        for contact in contacts:
            data = contact.strip().split(",")

            if len(data) != 3:
                continue

            name, phone, email = data

            if delete_name == name.lower():
                found = True
                continue

            updated_contacts.append(contact)

        with open(FILE_NAME, "w") as file:
            file.writelines(updated_contacts)

        if found:
            print("Contact deleted successfully!\n")
        else:
            print("Contact not found.\n")

    except FileNotFoundError:
        print("No contacts file found.\n")


def menu():
    while True:
        print("===== Contact Book =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            delete_contact()

        elif choice == "5":
            print("Exiting Contact Book...")
            break

        else:
            print("Invalid choice! Please try again.\n")


# Run the application
if __name__ == "__main__":
    menu()