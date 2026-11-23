contacts = {}

def add_contact(contacts):
        name = input("Enter the contact's name: ")
        phone = input("Enter the phone number: ")
        email = input("Enter the email: ")
        contacts[name] = {"phone":phone,"email":email}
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
        print("Contact deleted")
        view_contact(contacts)
    else:
        print("Contact not found")
if __name__ == "__main__":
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
                add_contact(contacts)
            elif user_input == 2:
                view_contact(contacts)
            elif user_input == 3:
                search_contact(contacts)
            elif user_input == 4:
                delete_contact(contacts)
            elif user_input == 5:
                break
            else:
                print("Invalid input")
                continue
        except ValueError:
            print("Input must be an integer")