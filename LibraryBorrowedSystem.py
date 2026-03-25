borrowed_books = []

while True:
    print("\n1 Borrow Book")
    print("2 Return Book")
    print("3 Show Borrowed Books")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        borrowed_books.append(book)
        print("Book borrowed")

    elif choice == "2":
        book = input("Enter book to return: ")
        if book in borrowed_books:
            borrowed_books.remove(book)
            print("Book returned")
        else:
            print("Book not found")

    elif choice == "3":
        print("Borrowed Books:", borrowed_books)

    elif choice == "4":
        break