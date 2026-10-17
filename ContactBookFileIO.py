import json

def load_contacts():
    try:
        with open("contacts.json", "r") as f:
            contacts = json.load(f)
            return contacts
    except FileNotFoundError:
        return {}

def save_contacts(contacts):
    with open("contacts.json", "w") as f:
        json.dump(contacts, f)

def add_contact(contacts):
        name = input("Enter the contact's name: ")
        name = name.lower()
        phone = input("Enter the phone number: ")
        email = input("Enter the email: ")
        email = email.lower()
        contacts[name] = {"phone":phone,"email":email}
        save_contacts(contacts)
        view_contact(contacts)

def view_contact(contacts):
    for n in contacts:
        print(f"{n} - Phone: {contacts[n]['phone']}, Email: {contacts[n]['email']}")
    if not contacts:
        print("No contacts found")

def search_contact(contacts):
    name = input("Search for contact: ")
    if name in contacts:
        print(f"{name} - Phone: {contacts[name]['phone']}, Email: {contacts[name]['email']}")
    else:
        print("Contact not found")

def delete_contact(contacts):
    name = input("Enter the contact name you'll like to delete: ")
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print("Contact deleted")
        view_contact(contacts)
    else:
        print("Contact not found")

contacts_ = load_contacts()
while True:
    print(""" 1. Add contact
              2. View contacts
              3. Search contact
              4. Delete contact
              5. Quit
          """)
    try:
        user_input = int(input("Choose any of the displayed numbers to perform their corresponding action: "))
        if user_input == 1:
            add_contact(contacts_)
        elif user_input == 2:
            view_contact(contacts_)
        elif user_input == 3:
            search_contact(contacts_)
        elif user_input == 4:
            delete_contact(contacts_)
        elif user_input == 5:
            break
        else:
            print("Invalid input")
            continue
    except ValueError:
        print("Input must be an integer")