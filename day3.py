import json
import logging
import os

# Logging Configuration
logging.basicConfig(
    filename="contact_manager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

FILE_NAME = "contacts.json"


# Custom Exception
class ContactNotFoundError(Exception):
    pass


# Load Contacts
def load_contacts():
    if not os.path.exists(FILE_NAME):
        logging.warning("contacts.json not found. Creating new contact list.")
        return []

    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)
            logging.info("Contacts loaded successfully.")
            return contacts

    except json.JSONDecodeError:
        logging.error("JSON file is corrupted.")
        print("Error: Contact file is corrupted. Starting with empty contact list.")
        return []

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return []


# Save Contacts
def save_contacts(contacts):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(contacts, file, indent=4)
        logging.info("Contacts saved successfully.")

    except Exception as e:
        logging.error(f"Error saving contacts: {e}")
        print("Could not save contacts.")


# Add Contact
def add_contact():
    try:
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")

        contacts = load_contacts()

        contacts.append({
            "name": name,
            "phone": phone
        })

        save_contacts(contacts)
        print("Contact Added Successfully!")

    except Exception as e:
        logging.error(f"Error adding contact: {e}")
        print("Something went wrong.")


# View Contacts
def view_contacts():
    contacts = load_contacts()

    if len(contacts) == 0:
        print("No contacts found.")
        return

    print("\n----- Contact List -----")
    for contact in contacts:
        print(f"Name : {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print("------------------------")


# Search Contact
def search_contact():
    try:
        name = input("Enter contact name: ")

        contacts = load_contacts()

        for contact in contacts:
            if contact["name"].lower() == name.lower():
                print("\nContact Found")
                print("Name :", contact["name"])
                print("Phone:", contact["phone"])
                break

        else:
            raise ContactNotFoundError("Contact not found.")

    except ContactNotFoundError as e:
        logging.warning(str(e))
        print(e)

    except Exception as e:
        logging.error(f"Search error: {e}")


# Main Menu
while True:

    print("\n===== Contact Manager =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_contact()

        elif choice == 2:
            view_contacts()

        elif choice == 3:
            search_contact()

        elif choice == 4:
            print("Thank You!")
            logging.info("Program exited.")
            break

        else:
            print("Invalid Choice.")

    except ValueError:
        logging.warning("User entered invalid menu choice.")
        print("Please enter a number only.")

    except Exception as e:
        logging.error(f"Unexpected error: {e}")

    finally:
        print("Operation Completed.")