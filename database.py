import sqlite3

def create_db():
    conn = sqlite3.connect("films.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS films (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT,
            year INTEGER,
            imdb REAL
        )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_db()
    print("Veritabanı oluşturuldu ✅")