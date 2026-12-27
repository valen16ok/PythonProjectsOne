## Who I am
Valentine Akubueze, a Computer Engineering graduate and backend developer. My aim is to get a graduate Software Engineering role.

## What this Repository contains
Python projects built to learn software engineering, each one building on the last, with tests where it matters.

### Weather App
An application which retrieves real time weather data through a weather API. Demonstrates my understanding of APIs, error handling, and mocked tests using built-in python tools.

### Currency Converter
An application which converts a given currency to another, through the use of a currency converter API. calls the Frankfurter API with a timeout, validates amounts (rejects NaN, infinity and bool), 17 tests with mocked requests.

### Notes App
A CLI-based application which allows you to add, update, list, find, and delete notes. chains a geocoding call to a weather call, API key kept in .env, 11 tests with mocked requests.


|         Project         |                                 What it does                                  |            Skills it shows             | Link |
|:-----------------------:|:-----------------------------------------------------------------------------:|:--------------------------------------:|:----:|
|       LibraryOOP        |      Allows interaction between a library member, book and the library.       |      Object-Oriented Programming       |   https://github.com/valen16ok/PythonProjectsOne/blob/master/library_oop.py   |
| Bank account simulator  |              Allows interaction with a customer's bank account.               |      Object-Oriented Programming       |   https://github.com/valen16ok/PythonProjectsOne/blob/master/bank_account_simulator.py   |
|   CSV Expense tracker   |                    Allows for the management of expenses.                     | File I/O (CSV), package structure, CLI |   https://github.com/valen16ok/PythonProjectsOne/tree/master/expense_tracker   |
|       Weather app       | Can retrieve the weather info of cities around the world using a weather API. |   Application Programming Interface    |   https://github.com/valen16ok/PythonProjectsOne/blob/master/basic_weather_app.py   |
|   Currency converter    |         Converts currencies from one form to the other using an API.          |   Application Programming Interface    |   https://github.com/valen16ok/PythonProjectsOne/blob/master/currency_converter.py   |
|  Contact book (SQLite)  |                Uses SQLite database to manage phone contacts.                 |               Databases                |   https://github.com/valen16ok/PythonProjectsOne/blob/master/contact_db.py   |
|        Notes app        |     Allows the adding, updating, deleting, finding and listing of notes.      | argparse CLI,SQLite,packaging,30 tests |   https://github.com/valen16ok/PythonProjectsOne/blob/master/notes_app/README.md  |

## Running the code and tests
* Clone the repo
```bash
   git clone https://github.com/valen16ok/PythonProjectsOne
   cd PythonProjectsOne 
```

* Install packages
```bash
   pip install requests python-dotenv pytest 
```
* Run the tests
```bash
    pytest
```
