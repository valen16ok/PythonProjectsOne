# Notes App
A command line note-taking app for planning, organizing and learning; backed by SQLite.

## Install and run
* No dependencies to  install (Standard Library only).
* Developed on Python 3.14.7
```bash
git clone https://github.com/valen16ok/PythonProjectsOne
cd PythonProjectsOne
python -m notes_app list
```
* python -m notes_app only works from the folder that contains notes_app
* The database lives in `notes.db` which is created after the first run

## Commands
* List: this command lists all notes in the database, with their respective titles and bodies.

   ```bash
   python -m notes_app list
   ```
   ```bash
   1. First - Take a shower
   2. Second - Brush teeth
   3. Third - Physics lecture notes
   4. Fourth - Force is mass times acceleration
   5. Fifth - Gravity is a constant 
   ```
* Add: this command adds a note to the database.
   ```bash
   python -m notes_app add "your_title" "your_body"
   ``` 
   ```bash
  Added note 6
   ```
  
* Find: this command returns any note(s) that match the search term. It ignores case.
   ```bash
   python -m notes_app find egg
   ``` 
     ```bash
   6. Groceries - Milk,egg,bread
   ``` 
 
* Update: this command updates the body of the specified note
   ```bash
   python -m notes_app update 6 "Milk,egg,bread,rice"
   ```  
     ```bash
   Note updated successfully
   ``` 
* Delete: this command deletes the specified note
   ```bash
   python -m notes_app delete 6
   ``` 
     ```bash
   Note deleted successfully
   ``` 
## Tests
To install pytest, run:
   ```bash
   pip install pytest
   ``` 
To run the test suite using `pytest`:

```bash
pytest
```
30 tests, all using in-memory or temporary databases, so they never touch your real notes.

## How it's built
* **db.py** - Handles data, never prints.
* **cli.py** - Contains argparse, enables cli interaction for the user.
* **models.py** - holds the Note class.

This separation ensured that `db.py` never prints. Because of this, I was able to test storage logic with an in-memory database with no CLI involvement.

## One lesson learnt
* Deleting the `WHERE` from `update_note` was caught by exactly one test; `test_update_leaves_other_notes_unchanged`. Without the `WHERE` clause, the bodies of all notes were updated, meaning it passed tests checking if that particular note was updated, but this particular test checked if only that note was updated and all other notes stayed the same.  Other notes were changed, and therefore the error was caught. This taught me that mutation testing can help spot weaknesses in your existing tests.

