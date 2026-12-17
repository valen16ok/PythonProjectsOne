from datetime import datetime
from notes_app.models import Note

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
    with conn:
         rows = conn.execute("INSERT INTO notes (title,body,created_at) VALUES (?,?,?)",(title,body,created_at))
    return rows.lastrowid

def find_notes(conn,term):
    escaped = term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    pattern =  f"%{escaped}%"

    rows = conn.execute(
            "SELECT id,title,body,created_at FROM notes"
            " WHERE title LIKE ? ESCAPE '\\' OR body LIKE ? ESCAPE '\\' ORDER BY id",
            (pattern,pattern),
    ).fetchall()
    return [Note(*row) for row in rows]

def list_notes(conn):
     rows = conn.execute(
         "SELECT id,title,body,created_at FROM notes ORDER BY id"
     ).fetchall()
     return [Note(*row) for row in rows]

def update_note(conn,note_id,new_body):
    with conn:
        rows = conn.execute("UPDATE notes SET body = ? WHERE id = ?", (new_body,note_id))
    if rows.rowcount == 0:
       raise NoteNotFoundError("Could not find a note with that id.")

def delete_note(conn,note_id):
        with conn:
            rows = conn.execute("DELETE FROM notes WHERE id = ? ", (note_id,))
        if rows.rowcount == 0:
            raise NoteNotFoundError("Could not find a note with that id.")
