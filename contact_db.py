import sqlite3
from pathlib import Path

class DuplicateContactError(Exception):
    pass

class EmptyNameError(Exception):
    pass

class ContactNotFoundError(Exception):
    pass

def create_table(conn):
    with conn:
        conn.execute("CREATE TABLE IF NOT EXISTS contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE COLLATE NOCASE, phone TEXT, email TEXT)")
        conn.commit()

def add_contact(conn, name, phone, email):
    name = name.strip().lower()
    if not name:
       raise EmptyNameError("Name cannot be empty")
    phone = phone.strip()
    email = email.strip().lower()
    try:
       with conn:
        conn.execute("INSERT INTO contacts (name, phone, email) VALUES (?,?,?)",(name, phone, email))
    except sqlite3.IntegrityError as em:
       raise DuplicateContactError(f"{name} already exists.") from em

def find_contacts(conn, name):
    name = name.strip().lower()
    return conn.execute("SELECT name,phone,email FROM contacts WHERE name = ?", (name,)).fetchall()

def delete_contact(conn,name):
    name = name.strip().lower()
    with conn:
        cursor = conn.execute("DELETE FROM contacts WHERE name = ?", (name,))
    if cursor.rowcount == 0 :
        raise ContactNotFoundError(f"{name} not found.")

def update_phone(conn,name,new_phone):
    name = name.strip().lower()
    with conn:
        cursor = conn.execute("UPDATE contacts SET phone = ? WHERE name = ?", (new_phone,name))
    if cursor.rowcount == 0:
        raise ContactNotFoundError(f"{name} not found.")

def main(db_path):
    conn = sqlite3.connect(db_path)
    try:
        create_table(conn)
        while True:

            initial_input = int(input("""Enter a number shown to perform corresponding action: 
                                0. Quit Program
                                1. Add contact
                                2. Find contact
                                3. Update contact phone number
                                4. Delete contact phone number                                
                                : """))
            if initial_input == 0:
                break
            elif initial_input == 1:
               name = input("Enter your name: ")
               phone = input("Enter your phone no: ")
               email = input("Enter your email: ")
               add_contact(conn,name, phone, email)
            elif initial_input == 2:
               name = input("Enter contact name: ")
               print(find_contacts(conn,name))
            elif initial_input == 3:
               name = input("Enter contact name: ")
               new_phone = input("Enter new phone number: ")
               update_phone(conn, name, new_phone)
            elif initial_input == 4:
               name = input("Enter contact name: ")
               delete_contact(conn,name)
            else:
                print("Invalid number.")
    except ValueError:
            print("Invalid, choose from numbers 0 to 4")
    except ContactNotFoundError as e:
           print(f"{e}")
    except EmptyNameError as e:
           print(f"{e}")
    except DuplicateContactError as e:
           print(f"{e}")
    finally:
        conn.close()

if __name__ == "__main__":
    main(Path(__file__).resolve().parent / "contacts.db")