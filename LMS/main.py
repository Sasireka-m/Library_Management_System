from db import create_tables
from books import add_book, view_books
from members import register_member, view_members
from transactions import issue_book, return_book, view_transactions
from db import create_tables
create_tables()
def main():
    create_tables()
    while True:
        print("\n=== Library Management System ===")
        print("1. Add Book")
        print("2. View Books")
        print("3. Register Member")
        print("4. View Members")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. View Transactions")
        print("8. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            title = input("Book Title: ")
            author = input("Author: ")
            category = input("Category: ")
            qty = int(input("Quantity: "))
            add_book(title, author, category, qty)
        elif choice == '2':
            view_books()
        elif choice == '3':
            name = input("Member Name: ")
            email = input("Email: ")
            phone = input("Phone: ")
            register_member(name, email, phone)
        elif choice == '4':
            view_members()
        elif choice == '5':
            mem_id = int(input("Member ID: "))
            book_id = int(input("Book ID: "))
            issue_book(mem_id, book_id)
        elif choice == '6':
            trans_id = int(input("Transaction ID: "))
            return_book(trans_id)
        elif choice == '7':
            view_transactions()
        elif choice == '8':
            print("Goodbye!")
            break
        else:
            print("Invalid option.")
if __name__ == "__main__":
    main()