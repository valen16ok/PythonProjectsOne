import logging
logger = logging.getLogger(__name__)

class BookAlreadyInStoreError(Exception):
    pass

class BookCurrentlyBorrowedError(Exception):
    pass

class BookNotOwnedError(Exception):
    pass

class BookNotFoundError(Exception):
    pass

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def __repr__(self):
        return f" {self.title} | {self.is_available} "

class Library:
    def __init__(self):
       self.books = []

    def lend_book(self, book_title):
        for b in self.books:
            if b.title == book_title and b.is_available:
                b.is_available = False
                return b
        return None

    def check_book_availability(self,book_title):
        #Book is in store
        #Book is currently not with a library member
        #If these two conditions hold, the book is available, if even one of them is false, the book is not available.

        #Check if the book is in store, loop through all the dictionaries in the list and find the specific book title.
        for b in self.books:
            if b.title == book_title and b.is_available:
               return True
        return False

    def add_book(self, title, author):
        for b in self.books:
            if b.title == title:
               raise BookAlreadyInStoreError(f"{title} is already in store.")
        book = Book(title,author)
        self.books.append(book)
        return book


    def remove_book(self, book_title):
        for b in self.books:
            if b.title == book_title and not b.is_available:
                raise BookCurrentlyBorrowedError(f"{book_title} is currently borrowed.")
            elif b.title == book_title and b.is_available:
                self.books.remove(b)
                logger.info(f"{book_title} removed successfully.")
                return b
        raise BookNotFoundError(f"{book_title} not found.")

class Member:
    def __init__(self, name):
        self.name = name
        self.books_in_use = []

    def borrow_book(self, book_title, library):
        #Enter the book you want to lend, then call self.lend_book() from Library.
        #If successful, add the book to the list of books you have.
           for b in library.books:
               if b.title == book_title and not b.is_available:
                   raise BookCurrentlyBorrowedError(f"Sorry {self.name}, {book_title} is currently borrowed.")
               elif b.title == book_title:
           #Lend book only sets the availability of the specified book to False, that's the only thing it does.
                   borrowed_book = library.lend_book(book_title)
                   self.books_in_use.append(borrowed_book)
                   logger.info(f"{book_title} successfully borrowed by {self.name}")
                   return True
           raise BookNotFoundError(f"{book_title} not found in the Library.")

    def return_book(self, book_title):
        for b in self.books_in_use:
            if b.title == book_title:
                b.is_available = True
                self.books_in_use.remove(b)
                logger.info(f"{book_title} successfully returned by {self.name}.")
                return b
        raise BookNotOwnedError(f"You do not own {book_title}.")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s : %(message)s")
    library_one = Library()
    library_one.add_book("Atomic Habits", "James Clear")
    library_one.add_book("The 5AM Club", "Robin Sharma")
    library_one.add_book("Ego is the Enemy", "Ryan Holiday")
    library_one.add_book("The Obstacle is the way", "Ryan Holiday")
    library_one.add_book("Meditations", "Marcus Aurelius")

    print(library_one.books)
    print(library_one.check_book_availability("Ego is the Enemy"))

    valentine = Member("Valentine")
    try:
        valentine.borrow_book("Meditations", library_one)
    except BookCurrentlyBorrowedError as e:
        print(f"{e}")
    except BookNotFoundError as e:
        print(f"{e}")
    print(library_one.books)

    amos = Member("Amos")
    try:
        amos.borrow_book("Meditations", library_one)
    except BookCurrentlyBorrowedError as e:
        print(f"{e}")
    except BookNotFoundError as e:
        print(f"{e}")
    print(library_one.books)

    try:
        library_one.remove_book("Meditations")
    except BookCurrentlyBorrowedError as e:
        print(f"{e}")
    except BookNotFoundError as e:
        print(f"{e}")
    print(library_one.books)

    library_one.add_book("Steve Jobs", "Walter Isaacson")
    library_one.add_book("The power of self-confidence", "Brian Tracy")

    try:
        valentine.return_book("Meditations")
    except BookNotOwnedError as e:
        print(f"{e}")
    print(library_one.books)

    try:
        amos.borrow_book("Meditations", library_one)
    except BookCurrentlyBorrowedError as e:
        print(f"{e}")
    except BookNotFoundError as e:
        print(f"{e}")
    print(library_one.books)

    try:
        amos.return_book("Meditations")
    except BookNotOwnedError as e:
        print(f"{e}")
    print(library_one.books)

    try:
        valentine.borrow_book("Meditations", library_one)
    except BookCurrentlyBorrowedError as e:
        print(f"{e}")
    except BookNotFoundError as e:
        print(f"{e}")

    print(library_one.books)

    try:
        library_one.remove_book("Meditations")
    except BookCurrentlyBorrowedError as e:
        print(f"{e}")
    except BookNotFoundError as e:
        print(f"{e}")
    print(library_one.books)

    try:
        valentine.return_book("Meditations")
    except BookNotOwnedError as e:
        print(f"{e}")

    try:
        library_one.remove_book("Meditations")
    except BookCurrentlyBorrowedError as e:
        print(f"{e}")
    except BookNotFoundError as e:
        print(f"{e}")

    # Expect: BookAlreadyInStoreError
    try:
        library_one.add_book("Atomic Habits", "James Clear")
    except BookAlreadyInStoreError as e:
        print(e)

    # Expect: BookNotOwnedError
    try:
        amos.return_book("Atomic Habits")
    except BookNotOwnedError as e:
        print(e)

    # Expect: BookNotFoundError
    try:
        valentine.borrow_book("Dune", library_one)
    except BookNotFoundError as e:
        print(e)

    # Expect: BookNotFoundError
    try:
        library_one.remove_book("Dune")
    except BookNotFoundError as e:
        print(e)
    print(library_one.books)
    #Testing and debugging is an important and normal part of building projects.