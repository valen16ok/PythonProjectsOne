import sqlite3
import pytest
from notes_app.cli import main
from notes_app.models import Note
from notes_app.db import (
    create_table,
    add_note,
    find_notes,
    delete_note,
    update_note,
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
    assert cursor == [Note(1,"The 3 commandments","Hear no evil, see no evil, speak no evil","2026-11-25T08:15:01")]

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
    assert cursor == [Note(1,"Finance","Investment,Business,Employee,Self-employed","2026-11-25T08:15:01")]

def test_delete_with_id_that_does_not_exist(conn):
    with pytest.raises(NoteNotFoundError):
        delete_note(conn,1)

def test_update_with_id_that_does_not_exist(conn):
    with pytest.raises(NoteNotFoundError):
        update_note(conn,1,"new body")

def test_search_percent_returns_correct_string(conn):
    add_note(conn,"boilerplate","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"%") == [Note(1,"boilerplate","save 100% today","2026-11-25T08:15:01")]

def test_searching_underscore_returns_correct_string(conn):
    add_note(conn,"boilerplate","snake_case","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "snakeCase", "2026-11-25T08:15:01")
    assert find_notes(conn,"_") == [Note(1,"boilerplate","snake_case","2026-11-25T08:15:01")]

def test_term_that_appears_only_in_the_body_finds_that_note(conn):
    add_note(conn,"boilerplate","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"save") == [Note(1,"boilerplate","save 100% today","2026-11-25T08:15:01")]

def test_term_that_matches_nothing_returns_empty_array(conn):
    add_note(conn,"boilerplate","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"zzz") == []

def test_like_ignores_case(conn):
    add_note(conn,"finance","save 100% today","2026-11-25T08:15:01")
    add_note(conn, "boilerplateTwo", "nothing", "2026-11-25T08:15:01")
    assert find_notes(conn,"FINANCE") == [Note(1,"finance","save 100% today","2026-11-25T08:15:01")]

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
    assert find_notes(conn,ATTACK) == []

def test_add_prints_id(capsys,tmp_path):
    code = main(["add", "T","B"], db_path=tmp_path /"t.db")
    assert code == 0
    assert "Added note 1" in capsys.readouterr().out

def test_add_blank_title_returns_1(capsys, tmp_path):
    code = main(["add", "","B"], db_path=tmp_path / "t.db")
    assert code == 1
    assert "empty" in capsys.readouterr().err.lower()

def test_empty_list_returns_no_notes_yet(capsys,tmp_path):
    code = main(["list"],db_path=tmp_path/"random.db")
    assert code == 0
    assert "No notes yet" in capsys.readouterr().out

def test_list_after_add(capsys,tmp_path):
    main(["add", "T", "B"], db_path=tmp_path/"random.db")
    code = main(["list"], db_path=tmp_path / "random.db")
    assert code == 0
    assert "1. T - B" in capsys.readouterr().out

def test_find_finds_a_note(capsys,tmp_path):
    main(["add","T","B"], db_path=tmp_path/"random.db")
    code = main(["find","T"],db_path=tmp_path/"random.db")
    assert code == 0
    assert "1. T - B" in capsys.readouterr().out

def test_update_changes_body_(capsys,tmp_path):
    main(["add","T","old"], db_path=tmp_path/"random.db")
    code = main(["update","1","new body"],db_path=tmp_path/"random.db")

    assert code == 0
    assert "Note updated successfully" in capsys.readouterr().out

    code_two = main(["find","new"],db_path=tmp_path/"random.db")
    out = capsys.readouterr().out

    assert code_two == 0
    assert "old" not in out
    assert "new body" in out

def test_delete_removes_note(capsys,tmp_path):
    main(["add","T","B"], db_path=tmp_path/"random.db")
    code = main(["delete","1"], db_path=tmp_path/"random.db")
    assert code == 0
    assert "Note deleted successfully" in capsys.readouterr().out

def test_missing_id_returns_one(capsys,tmp_path):
    main(["add","T","B"], db_path=tmp_path/"random.db")
    code = main(["delete","2"],db_path=tmp_path/"random.db")
    assert code == 1
    assert "Could not find a note with that id." in capsys.readouterr().err

def test_non_numeric_id_raises_system_exit(tmp_path):
    with pytest.raises(SystemExit) as exc:
         main(["delete","a"], db_path=tmp_path/"t.db")
    assert exc.value.code == 2
    assert not (tmp_path/"t.db").exists()

def test_update_on_missing_id(capsys,tmp_path):
    code = main(["update","2","new body"],db_path=tmp_path/"random.db")
    assert code == 1
    assert "Could not find a note with that id." in capsys.readouterr().err

def test_find_with_no_match(capsys,tmp_path):
    code = main(["find","random body"],db_path=tmp_path/"random.db")
    assert code == 0
    assert "No notes found." in capsys.readouterr().out

def test_add_then_list(capsys,tmp_path):
    main(["add","title","body"],db_path=tmp_path/"random.db")
    main(["list"],db_path=tmp_path/"random.db")
    assert "1. title - body" in capsys.readouterr().out

def test_update_leaves_other_notes_unchanged(conn):
    add_note(conn,"First","old body 1","2026-12-13T09:00:00")
    add_note(conn,"Second", "old body 2","2026-12-13T09:00:00")

    update_note(conn,1,"new body")

    assert find_notes(conn,"First") == [Note(1, "First", "new body", "2026-12-13T09:00:00")]
    assert find_notes(conn,"Second") == [Note(2, "Second", "old body 2", "2026-12-13T09:00:00")]

def test_note_object(conn):
    add_note(conn,"The 3 commandments","Hear no evil, see no evil, speak no evil","2026-11-25T08:15:01")
    cursor = find_notes(conn,"The 3 commandments")
    assert cursor == [Note(1,"The 3 commandments","Hear no evil, see no evil, speak no evil","2026-11-25T08:15:01")]