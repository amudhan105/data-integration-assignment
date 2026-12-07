import csv
import sqlite3

def import_csv_to_db(csv_file="users.csv", db_file="users.db"):
  conn = sqlite3.connect(db_file)
  cursor = conn.cursor()
  cursor.execute("""
     CREATE TABLE IF NOT EXISTS users (
         id INTEGER PRIMARY KEY AUTOINCREMENT,
         name TEXT NOT NULL,
         email TEXT UNIQUE NOT NULL
         )
    """)

  with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
      name = row.get("name", "").strip()
      email = row.get("email", "").strip()
      if name and "@" in email:
        try:
          cursor.execute(
              "INSERT OR IGNORE INTO users (name, email) VALUES (?,?)",
              (name, email)
          )
        except Exception as e:
          print(f"Skipped {row}: {e}")

  conn.commit()
  cursor.execute("SELECT * FROM users")
  print(cursor.fetchall())
  conn.close()

if __name__ == "__main__":
  import_csv_to_db()    