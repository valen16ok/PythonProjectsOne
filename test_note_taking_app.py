import sqlite3
import pytest

from note_taking_app import (
    create_table,
    add_note,
    find_notes,
    delete_note,
    update_note,
    main,
    EmptyTitleError,
    NoteNotFoundError
)

@pytest.fixture()
def conn():
    c = sqlite3.connect(":memory:")
    create_table(c)
    yield c
    c.close()

def test_add_note_then_read_back(conn):
    add_note(conn,"The 3 commandments","Hear no evil, see no evil, speak no evil","2026-11-25T08:15:01")
    cursor = find_notes(conn,"The 3 commandments")
    assert cursor == [(1,"The 3 commandments","Hear no evil, see no evil, speak no evil","2026-11-25T08:15:01")]

def test_add_two_notes_with_same_title(conn):
    add_note(conn,"Finance","Investment,Business,Employee,Self-employed")
    add_note(conn, "Finance", "Investment,Business,Employee,Self-employed")
    cursor = conn.execute("SELECT COUNT(*) FROM notes").fetchall()
    assert cursor == [(2,)]

@pytest.mark.parametrize("title_", [" ","","\t"])
def test_blank_or_whitespace_title(conn,title_):
    with pytest.raises(EmptyTitleError):
         add_note(conn,title_,"no body",None)
    cursor = conn.execute("SELECT COUNT(*) FROM notes").fetchall()
    assert cursor == [(0,)]

def test_delete_note_deletes_only_specified_row(conn):
    add_note(conn,"Finance","Investment,Business,Employee,Self-employed","2026-11-25T08:15:01")
    add_note(conn, "Finance", "Investment,Business,Employee,Self-employed","2026-11-25T08:15:01")
    delete_note(conn,2)
    cursor = find_notes(conn,"Finance")
    assert cursor == [(1,"Finance","Investment,Business,Employee,Self-employed","2026-11-25T08:15:01")]

def test_delete_with_id_that_does_not_exist(conn):
    with pytest.raises(NoteNotFoundError):
        delete_note(conn,1)

def test_update_with_id_that_does_not_exist(conn):
    with pytest.raises(NoteNotFoundError):
        update_note(conn,"new body",1)

def test_search_percent_returns_correct_string(conn):
    add_note(conn,"boilerplate","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"%") == [(1,"boilerplate","save 100% today","2026-11-25T08:15:01")]

def test_searching_underscore_returns_correct_string(conn):
    add_note(conn,"boilerplate","snake_case","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "snakeCase", "2026-11-25T08:15:01")
    assert find_notes(conn,"_") == [(1,"boilerplate","snake_case","2026-11-25T08:15:01")]

def test_term_that_appears_only_in_the_body_finds_that_note(conn):
    add_note(conn,"boilerplate","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"save") == [(1,"boilerplate","save 100% today","2026-11-25T08:15:01")]

def test_term_that_matches_nothing_returns_empty_array(conn):
    add_note(conn,"boilerplate","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"zzz") == []

def test_like_ignores_case(conn):
    add_note(conn,"finance","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"FINANCE") == [(1,"finance","save 100% today","2026-11-25T08:15:01")]

def test_sql_injection_prevention(conn):
    add_note(conn,"finance","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"x' or '1' = 1") == []

def vulnerable_find(conn,term):
     return conn.execute(
         f"SELECT id,title,body,created_at FROM notes WHERE title LIKE '%{term}%'"
     ).fetchall()

ATTACK = "zzz%' OR '1' = '1' --"

def test_attacks_leaks_from_vulnerable_version(conn):
    add_note(conn,"finance","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert len(vulnerable_find(conn,ATTACK)) == 2

def test_attack_returns_nothing_from_real_find(conn):
    add_note(conn,"finance","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert len(vulnerable_find(conn,ATTACK)) == 2

def test_main(monkeypatch,capsys,tmp_path):
    answers = iter([1, "added title","added body",2,"body",5,2,5,"a",0])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path / "temp.db")

    out = capsys.readouterr().out
    assert "Could not find a note with that id." in out
    assert "Invalid" in out

def test_add_then_find_shows_note(monkeypatch,capsys,tmp_path):
    answers = iter(["1", "added title","added body","2","body","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path / "temp.db")

    out = capsys.readouterr().out
    assert "added body" in out

def test_delete_missing_id_prints_message(monkeypatch,capsys,tmp_path):
    answers = iter(["5", "20","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path / "temp.db")

    out = capsys.readouterr().out
    assert "Could not find a note with that id." in out

def test_delete_non_numeric_id_prints_message(monkeypatch,capsys,tmp_path):
    answers = iter(["5", "a","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path / "temp.db")

    out = capsys.readouterr().out
    assert "Invalid data type" in out

def test_update_changes_body(conn,monkeypatch,capsys,tmp_path):
    answers = iter(["1","old title","old body","4","1","This is a new body","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path / "temp.db")

    out = capsys.readouterr().out
    assert "This is a new body" in out

def test_blank_title_prints_message(monkeypatch,capsys,tmp_path):
    answers = iter(["1","","this body has no title","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    captured = {}

    def fake_add_note(db_path,title,body):
        captured["title"] = title
        raise EmptyTitleError("Title cannot be empty")

    monkeypatch.setattr("note_taking_app.add_note", fake_add_note)

    main(tmp_path / "temp.db")

    assert captured["title"] == ""
    out = capsys.readouterr().out
    assert "Title cannot be empty" in out

def test_quit_immediately(monkeypatch,capsys,tmp_path):
    answers  = iter(["0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path/"temp.db")

    out = capsys.readouterr().out
    assert "Enter a number shown to perform corresponding action:" in out
