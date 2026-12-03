class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed:
            print(f"'{self.title}' is already borrowed.")
        else:
            self.is_borrowed = True
            print(f"You have borrowed '{self.title}'.")

    def return_book(self):
        if not self.is_borrowed:
            print(f"'{self.title}' was not borrowed.")
        else:
            self.is_borrowed = False
            print(f"You have returned '{self.title}'.")

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by {self.author} [{status}]"


book1 = Book("Python Crash Course", "Eric Matthes")
book2 = Book("Clean Code", "Robert C. Martin")
book3 = Book("The Pragmatic Programmer", "Andrew Hunt")

print("=" * 42)
print(" LIBRARY SYSTEM")
print("=" * 42)

print("\n--- Initial Inventory ---")
print(book1)
print(book2)
print(book3)

print("\n--- Borrowing Books ---")
book1.borrow()
book2.borrow()
book1.borrow()

print("\n--- Returning Books ---")
book1.return_book()
book3.return_book()

print("\n--- Updated Inventory ---")
print(book1)
print(book2)
print(book3)
