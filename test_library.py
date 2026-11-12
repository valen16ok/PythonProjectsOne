import pytest

from library_oop import Library, BookAlreadyInStoreError, Member, BookNotFoundError, BookNotOwnedError, BookCurrentlyBorrowedError

@pytest.fixture()
def library():
    return Library()

def test_add_duplicate_book_raises(library):
    library.add_book("Atomic Habits", "James Clear")
    with pytest.raises(BookAlreadyInStoreError):
        library.add_book("Atomic Habits", "James Clear")

def test_book_not_found(library):
    valentine = Member("Valentine")
    with pytest.raises(BookNotFoundError):
        valentine.borrow_book("Atomic Habits", library)

def test_return_a_different_book_raises(library):
    amos = Member("Amos")
    book = library.add_book("The Daily Stoic", "Ryan Holiday")
    amos.borrow_book("The Daily Stoic", library)
    with pytest.raises(BookNotOwnedError):
        amos.return_book("Meditations")
    assert book.is_available is False
    assert book in amos.books_in_use

def test_remove_missing_book_raises(library):
    with pytest.raises(BookNotFoundError):
         library.remove_book("Dune")

def test_borrow_marks_book_unavailable(library):
    book = library.add_book("Atomic Habits", "James Clear")
    valentine = Member("Valentine")

    valentine.borrow_book("Atomic Habits", library)

    assert book.is_available is False
    assert book in valentine.books_in_use

def test_return_marks_books_available(library):
    valentine = Member("Valentine")

    book = library.add_book("Meditations", "Marcus Aurelius")

    valentine.borrow_book("Meditations", library)

    assert book.is_available is False

    valentine.return_book("Meditations")

    assert book.is_available is True
    assert book not in valentine.books_in_use

def test_if_library_empty_after_remove_one_book(library):

    library.add_book("Meditations", "Marcus Aurelius")
    library.remove_book("Meditations")

    assert library.books == []

def test_cannot_borrow_a_book_someone_else_has(library):
    library.add_book("Atomic Habits", "James Clear")
    valentine = Member("Valentine")
    amos = Member("Amos")

    valentine.borrow_book("Atomic Habits", library)

    with pytest.raises(BookCurrentlyBorrowedError):
        amos.borrow_book("Atomic Habits", library)

def test_return_unborrowed_book_raises(library):
    amos = Member("Amos")

    book = library.add_book("Meditations", "Marcus Aurelius")

    assert book.is_available is True
    assert book not in amos.books_in_use

    with pytest.raises(BookNotOwnedError):
        amos.return_book("Meditations")

def test_remove_book_on_a_borrowed_book(library):
    amos = Member("Amos")

    book = library.add_book("Meditations", "Marcus Aurelius")
    amos.borrow_book("Meditations", library)

    with pytest.raises(BookCurrentlyBorrowedError):
        library.remove_book("Meditations")

    assert book in library.books

