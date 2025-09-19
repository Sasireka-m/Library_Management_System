from db import get_connection
from datetime import datetime
def issue_book(member_id, book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM members WHERE member_id = ?", (member_id,))
    if not cursor.fetchone():
        print("Member ID does not exist.")
        conn.close()
        return
    cursor.execute("SELECT quantity FROM books WHERE book_id = ?", (book_id,))
    result = cursor.fetchone()
    if result and result[0] > 0:
        cursor.execute("UPDATE books SET quantity = quantity - 1 WHERE book_id = ?", (book_id,))
        cursor.execute("INSERT INTO transactions (member_id, book_id, issue_date, status) VALUES (?, ?, ?, ?)",
                       (member_id, book_id, datetime.now().date(), "Issued"))
        conn.commit()
        print("Book issued successfully.")
    else:
        print("Book not available.")
    conn.close()
def return_book(trans_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT book_id FROM transactions WHERE trans_id = ? AND status = 'Issued'", (trans_id,))
    result = cursor.fetchone()
    if result:
        book_id = result[0]
        cursor.execute("UPDATE books SET quantity = quantity + 1 WHERE book_id = ?", (book_id,))
        cursor.execute("UPDATE transactions SET return_date = ?, status = 'Returned' WHERE trans_id = ?",
                       (datetime.now().date(), trans_id))
        conn.commit()
        print("Book returned successfully.")
    else:
        print("Invalid transaction ID or already returned.")
    conn.close()
def view_transactions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions")
    for row in cursor.fetchall():
        print(row)
    conn.close()