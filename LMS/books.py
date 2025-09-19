from db import get_connection
def add_book(title, author, category, quantity):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO books (title, author, category, quantity) VALUES (?, ?, ?, ?)", 
                   (title, author, category, quantity))
    conn.commit()
    conn.close()
def view_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        print(row)
    conn.close()