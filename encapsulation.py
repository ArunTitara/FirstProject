class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        
class Library:
    def __init__(self):
        self.books = []
        
    def add_books(self, book):
        self.books.append(book)
    
    def show_book(self):
        if not self.books:
            print("No books in library.")
        else:
            for book in self.books:
                print(f"Title: {book.title}, Author: {book.author}")
    

# Create Book objects
book1 = Book("Harry Potter", "Ram")
book2 = Book("The Art of Love", "Shyam")

library = Library()
library.add_books(book1)
library.add_books(book2)

library.show_book()
