from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("films.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    films = conn.execute('SELECT * FROM films').fetchall()
    conn.close()
    return render_template('index.html', films=films)

@app.route("/add", methods=["GET", "POST"])
def add_film():
    if request.method == "POST":
        title = request.form["title"]
        genre = request.form["genre"]
        year = request.form["year"]
        imdb = request.form["imdb"]

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO films (title, genre, year, imdb) VALUES (?, ?, ?, ?)",
            (title, genre, year, imdb)
        )
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("add.html")


@app.route("/delete/<int:film_id>")
def delete_film(film_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM films WHERE id = ?", (film_id,))
    conn.commit()
    conn.close()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)


