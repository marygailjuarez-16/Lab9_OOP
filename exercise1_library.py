class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available

    def borrow(self):
        if self.available:
            self.available = False
            return f"'{self.title}' has been borrowed."
        return f"'{self.title}' is currently unavailable."

    def return_book(self):
        self.available = True
        return f"'{self.title}' has been returned."

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"[{self.isbn}] {self.title} by {self.author} ({status})"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        return f"Added '{book.title}' to {self.name}."

    def find_book_by_isbn(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def borrow_book(self, isbn):
        book = self.find_book_by_isbn(isbn)
        if book:
            return book.borrow()
        return f"No book found with ISBN {isbn}."

    def return_book(self, isbn):
        book = self.find_book_by_isbn(isbn)
        if book:
            return book.return_book()
        return f"No book found with ISBN {isbn}."

    def display_books(self):
        print(f"=== {self.name} Catalog ===")
        for book in self.books:
            print(book)


lib = Library("City Central Library")
b1 = Book("Python Crash Course", "Eric Matthes", "978-1593279288")
b2 = Book("Clean Code", "Robert C. Martin", "978-0132350884")

print(lib.add_book(b1))
print(lib.add_book(b2))
lib.display_books()

print(lib.borrow_book("978-1593279288"))
print(lib.borrow_book("978-1593279288"))
lib.display_books()

print(lib.return_book("978-1593279288"))
lib.display_books()