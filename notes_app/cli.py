import argparse
import sqlite3
import sys
from pathlib import Path

from notes_app.db import (
    create_table, add_note, EmptyTitleError, list_notes, NoteNotFoundError, find_notes, update_note, delete_note
)

DEFAULT_DB = Path(__file__).resolve().parent.parent / "notes.db"

def build_parser():
    parser = argparse.ArgumentParser(prog="notes_app")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a note")
    add.add_argument("title")
    add.add_argument("body")

    find = sub.add_parser("find",help="find a note")
    find.add_argument("term")

    update = sub.add_parser("update",help="update a note")
    update.add_argument("note_id",type=int)
    update.add_argument("new_body")

    delete_ = sub.add_parser("delete", help="delete a note")
    delete_.add_argument("note_id",type=int)

    sub.add_parser("list", help="list all notes")

    return parser

def print_notes(notes):
    for note in notes:
        print(f"{note.id}. {note.title} - {note.body}")

def main(argv=None, db_path=DEFAULT_DB):
    args = build_parser().parse_args(argv)
    conn = sqlite3.connect(db_path)
    try:
        create_table(conn)
        if args.command == "add":
            try:
                note_id = add_note(conn, args.title, args.body)
            except EmptyTitleError as e:
                print(e, file=sys.stderr)
                return 1
            print(f"Added note {note_id}")
        elif args.command == "find":
            rows = find_notes(conn,args.term)
            if not rows:
                print("No notes found.")
            else:
                print_notes(rows)
        elif args.command == "list":
            rows = list_notes(conn)
            if not rows:
                print("No notes yet")
            else:
                print_notes(rows)
        elif args.command == "update":
            try:
                update_note(conn,args.note_id, args.new_body)
            except NoteNotFoundError as e:
                print(e, file=sys.stderr)
                return 1
            print(f"Updated note {args.note_id}")
        elif args.command == "delete":
            try:
                delete_note(conn, args.note_id)
            except NoteNotFoundError as e:
                print(e, file=sys.stderr)
                return 1
            print("Note deleted successfully")
        return 0
    finally:
        conn.close()

