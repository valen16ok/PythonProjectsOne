import pytest
import sqlite3
from contact_db import (
    create_table,
    add_contact,
    find_contacts,
    delete_contact,
    update_phone,
    main,
    DuplicateContactError,
    EmptyNameError,
    ContactNotFoundError)

@pytest.fixture()
def conn():
    c = sqlite3.connect(":memory:")
    create_table(c)
    yield c
    c.close()

@pytest.fixture()
def name():
    return "Val Jr"

def test_add_contacts_lower_case_properly(conn,name):
    add_contact(conn, name, "+234-234", "okeyak200@gmail.com")
    row = conn.execute("SELECT name FROM contacts").fetchone()
    assert row == ("val jr",)

def test_data_persists(tmp_path):
    db = tmp_path / "test.db"
    conn = sqlite3.connect(db)
    create_table(conn)
    add_contact(conn,"Ada", "1","a@x.com")
    conn.close()

    conn2 = sqlite3.connect(db)
    assert conn2.execute("SELECT name FROM contacts").fetchone() == ("ada",)
    conn2.close()

def test_a_missing_name_returns_empty_array(conn):
    add_contact(conn, "Honour", "+234-234", "honour@gmail.com")
    contact_to_find = find_contacts(conn,"Miracle")
    assert contact_to_find == []

def test_added_contact_is_found(conn):
    add_contact(conn, "Honour", "+234-234", "honour@gmail.com")
    rows = find_contacts(conn,"HONOUR")
    assert len(rows) == 1
    assert rows == [("honour","+234-234","honour@gmail.com")]

def test_sql_injection_attempt_fails(conn):
    add_contact(conn,"Katrina","+234-234","katrina@gmail.com")
    add_contact(conn, "Oseaghe", "+234-234", "oseaghe@gmail.com")
    add_contact(conn, "Joanna", "+234-234", "joanna@gmail.com")
    assert find_contacts(conn,"'x' or '1' = '1'") == []

def test_blank_name_returns_empty_name_error(conn):
    with pytest.raises(EmptyNameError):
         add_contact(conn, "", "+234-234", "katrina@gmail.com")
    assert conn.execute("SELECT COUNT(*) FROM contacts").fetchall() == [(0,)]

def test_ada_then_ada_returns_duplicate_contact_error(conn):
    with pytest.raises(DuplicateContactError):
        add_contact(conn, "Ada", "+234-234", "joanna@gmail.com")
        add_contact(conn, "ada", "+234-234", "joanna@gmail.com")
    assert conn.execute("SELECT COUNT(*) FROM contacts").fetchall() == [(1,)]

def test_add_then_delete_returns_empty_array(conn):
    add_contact(conn, "ada", "+234-234", "joanna@gmail.com")
    delete_contact(conn,"ADA")
    assert find_contacts(conn, "Ada") == []

def test_delete_name_that_doesnt_exist_returns_contact_not_found_error(conn):
    with pytest.raises(ContactNotFoundError):
         delete_contact(conn, "Aderonke")

def test_delete_contacts_deletes_only_specified_row(conn):
    add_contact(conn, "ada", "+234-234", "ada@gmail.com")
    add_contact(conn, "ade", "+234-234", "ade@gmail.com")
    delete_contact(conn,"ade")
    assert find_contacts(conn, "Ada") == [("ada","+234-234","ada@gmail.com")]

def test_updating_existing_contact_and_reading_new_phone_back(conn):
    add_contact(conn,"ada","+234-234", "ada@gmail.com")
    add_contact(conn, "ade", "+234-234", "ada@gmail.com")
    update_phone(conn,"ada","+1-1")
    rows = find_contacts(conn,"ada")
    assert rows[0][1] == "+1-1"

def test_updating_missing_name_returns_contact_not_found_error(conn):
    with pytest.raises(ContactNotFoundError):
         update_phone(conn,"ada","+1-1")

def test_update_contacts_deletes_only_specified_row(conn):
    add_contact(conn, "ada", "+234-234", "ada@gmail.com")
    add_contact(conn, "ade", "+234-234", "ada@gmail.com")
    update_phone(conn,"ada","+1-1")
    assert find_contacts(conn,"ade") == [("ade", "+234-234", "ada@gmail.com")]

def test_add_then_find(monkeypatch,capsys,tmp_path):
    answers = iter(["1","Valentine","+234","okey@gmail.com","2","Valentine","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    main(tmp_path/"test.db")
    captured = capsys.readouterr().out
    assert "okey@gmail.com" in captured
    conn = sqlite3.connect(tmp_path/"test.db")
    assert conn.execute("SELECT name,phone,email FROM contacts").fetchall() == [("valentine","+234","okey@gmail.com")]
    conn.close()

def test_delete_missing_contact_prints_message(monkeypatch,capsys,tmp_path):
    answers = iter(["4","ValentiNe","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    main(tmp_path / "test.db")
    captured = capsys.readouterr().out
    assert "valentine not found" in captured

def test_quit_immediately(monkeypatch,capsys,tmp_path):
    answers = iter(["0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    main(tmp_path / "test.db")
    captured = capsys.readouterr().out
    assert "Quit" not in captured

def test_invalid_menu_choice(monkeypatch,capsys,tmp_path):
    answers = iter(["abc","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    main(tmp_path / "test.db")
    captured = capsys.readouterr().out
    assert "Invalid" in captured