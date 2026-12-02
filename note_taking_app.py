from datetime import datetime
import sqlite3
from pathlib import Path

class NoteNotFoundError(Exception):
      pass

class EmptyTitleError(Exception):
      pass

def create_table(conn):
    with conn:
        conn.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT NOT NULL, body TEXT, created_at TEXT)")

def add_note(conn,title,body,created_at=None):
    if created_at is None:
       created_at = datetime.now().isoformat(timespec="seconds")
    title = title.strip()
    if not title:
        raise EmptyTitleError("Title cannot be empty")
    try:
        with conn:
             rows = conn.execute("INSERT INTO notes (title,body,created_at) VALUES (?,?,?)",(title,body,created_at))
    except sqlite3.OperationalError:
           raise
    return rows.lastrowid

def find_notes(conn,term):
    escaped = term.replace("\\","\\\\").replace("%","\\%").replace("_","\\_")
    pattern =  f"%{escaped}%"
    try:
        with conn:
             rows = conn.execute(
                "SELECT id,title,body,created_at FROM notes"
                " WHERE title LIKE ? ESCAPE '\\' OR body LIKE ? ESCAPE '\\' ORDER BY id",
                (pattern,pattern))
             if not rows.rowcount:
                return "No notes found"
             else:
                 return rows.fetchall()
    except sqlite3.OperationalError:
           raise

def list_all_notes(conn):
    try:
        with conn:
             rows = conn.execute("SELECT * FROM notes").fetchall()
             print(rows)
    except sqlite3.OperationalError:
           raise

def delete_note(conn,note_id):
    try:
        with conn:
            rows = conn.execute("DELETE FROM notes WHERE id = ? ", (note_id,))
        if rows.rowcount == 0:
            raise NoteNotFoundError("Could not find a note with that id.")
    except sqlite3.OperationalError:
           raise

def update_note(conn,note_id,new_body):
    try:
        with conn:
            rows = conn.execute("UPDATE notes SET body = ? WHERE id = ?", (new_body,note_id,))
        if rows.rowcount == 0:
           raise NoteNotFoundError("Could not find a note with that id.")
        else:
            # return rows.fetchall()
            return new_body
    except sqlite3.OperationalError:
           raise

def main(db_path):
    conn = sqlite3.connect(db_path)
    try:
        create_table(conn)
        while True:
            try:
                print("""Enter a number shown to perform corresponding action:
                                          0. Quit program
                                          1. Add note
                                          2. Find note
                                          3. List all notes
                                          4. Update note
                                          5. Delete note
                                          """)
                initial_input = int(input(": "))
                if initial_input == 0:
                    break
                elif initial_input == 1:
                    title = input("Enter new title: ")
                    body = input("Enter new body: ")
                    add_note(conn,title,body)
                elif initial_input == 2:
                    term = input("Enter search term: ")
                    print(find_notes(conn,term))
                elif initial_input == 3:
                     list_all_notes(conn)
                elif initial_input == 4:
                    try:
                        note_id = int(input("Enter id of note you want to update: "))
                        new_body = input("Enter updated body: ")
                        print(update_note(conn,note_id,new_body))
                    except ValueError:
                        print("Invalid data type, enter an integer")
                elif initial_input == 5:
                    try:
                        note_id = int(input("Enter id of note you want to delete: "))
                        delete_note(conn, note_id)
                    except ValueError:
                        print("Invalid data type, enter an integer")
            except ValueError:
                print("Enter a number from 0 to 5")
            except EmptyTitleError as e:
                print(f"{e}")
            except NoteNotFoundError as e:
                print(f"{e}")
    finally:
        conn.close()

if __name__ == "__main__":
   main(Path(__file__).resolve().parent/"notes.db")