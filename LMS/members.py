from db import get_connection
def register_member(name, email, phone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO members (name, email, phone) VALUES (?, ?, ?)", 
                   (name, email, phone))
    conn.commit()
    conn.close()
def view_members():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM members")
    for row in cursor.fetchall():
        print(row)
    conn.close()