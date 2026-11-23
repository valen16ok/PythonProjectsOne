import sqlite3

# conn = sqlite3.connect(":memory:") #A throwaway database that lives in RAM
# conn.execute("CREATE TABLE contacts (name TEXT, phone TEXT)")
# conn.execute("INSERT INTO contacts VALUES (?, ?)", ("Ada", "123"))
# conn.execute("INSERT INTO contacts VALUES (?, ?)", ("Ben", "456"))
# conn.execute("INSERT INTO contacts VALUES (?, ?)", ("Ada", "456"))
# sqlite3.connect("scratch.db")
#
# for row in conn.execute("SELECT name, phone FROM contacts WHERE name = ?", ("Ada",)):
#     print(row)

conn = sqlite3.connect(":memory:") #A throwaway database that lives in RAM
conn.execute("CREATE TABLE contacts (name TEXT, phone TEXT)")
conn.execute("INSERT INTO contacts VALUES (?, ?)", ("Ada", "123"))
conn.execute("INSERT INTO contacts VALUES (?, ?)", ("Ben", "456"))
conn.commit()

name = "x' or '1' = '1"

query = f"SELECT name, phone FROM contacts WHERE name = '{name}'"
print(query)
print(conn.execute(query).fetchall())

print(conn.execute("SELECT name, phone FROM contacts WHERE name = ?", (name,)).fetchall())