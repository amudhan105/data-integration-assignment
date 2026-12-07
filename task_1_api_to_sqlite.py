import requests
import sqlite3
import json

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"

def fetch_and_store():
  response = requests.get(API_URL, timeout=10)
  response.raise_for_status()
  data = response.json()
  books = data.get("docs", [])

  conn = sqlite3.connect("books.db")
  cursor = conn.cursor()
  cursor.execute("""
      CREATE TABLE IF NOT EXISTS books (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          title TEXT,
          author TEXT,
          publication_year INTEGER)""")

  for book in books:
    title = book.get("title", "Unknown")
    author = ", ".join(book.get("author_name", ["Unknown"]))
    year = book.get("first_publish_year", 0)
    cursor.execute(
      "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
      (title, author, year)
    )
  conn.commit()

  cursor.execute("SELECT * FROM books")
  for row in cursor.fetchall():
    print(row)
  conn.close()

if __name__ == "__main__":
  fetch_and_store()