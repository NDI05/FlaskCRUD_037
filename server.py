import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "book.db"

def connection_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connection_db()
    conn.execute('''
    CREATE TABLE IF NOT EXISTS books(
    id_book INTEGER PRIMARY KEY AUTOINCREMENT,
    judul VARCHAR(100) NOT NULL,
    penulis VARCHAR(100) NOT NULL
    )
    ''')

@app.route('/')
def index():
    conn = connection_db()
    books = conn.execute("SELECT * FROM books").fetchall()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        judul = request.form['judul']
        penulis = request.form['penulis']
        conn = connection_db()
        conn.execute("INSERT INTO books (judul, penulis) VALUES (?, ?)", (judul, penulis))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id_book>', methods=['GET', 'POST'])
def edit_book(id_book):
    conn = connection_db()
    book = conn.execute("SELECT * FROM books WHERE id_book = ?", (id_book,)).fetchone()
    if not book:
        return "Book not found", 404
    
    if request.method == 'POST':
        judul = request.form['judul']
        penulis = request.form['penulis']
        conn.execute("UPDATE books SET judul = ?, penulis = ? WHERE id_book = ?", (judul, penulis, id_book))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('edit.html', book=book)

@app.route('/delete/<int:id_book>')
def delete_book(id_book):
    conn = connection_db()
    conn.execute("DELETE FROM books WHERE id_book = ?", (id_book,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)