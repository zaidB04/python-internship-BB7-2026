# Day 7 - Task 7: Library Class

class Library:

    def __init__(self):
        self.__books = []

    def add_book(self, title):
        self.__books.append(title)
        print("Book Added:", title)

    def remove_book(self, title):
        if title in self.__books:
            self.__books.remove(title)
            print("Book Removed:", title)
        else:
            print("Book Not Found:", title)

    def list_books(self):
        print("\nAvailable Books:")

        if not self.__books:
            print("No books available.")
        else:
            for book in self.__books:
                print("-", book)


library = Library()

library.add_book("Python Programming")
library.add_book("Learning Java")
library.add_book("Web Development")
library.add_book("Data Structures")

library.list_books()

library.remove_book("Learning Java")
library.remove_book("C Programming")

library.list_books()