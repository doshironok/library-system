from models import Book, Reader

class Library:
    def __init__(self):
        self.books = {}          # ISBN → Book
        self.readers = {}        # ID → Reader
        self.borrowed = {}       # ISBN → Reader ID

    def add_book(self, title: str, author: str, isbn: str):
        if isbn in self.books:
            print(f"Книга с ISBN {isbn} уже существует.")
            return False
        self.books[isbn] = Book(title, author, isbn)
        print(f"Книга '{title}' добавлена.")
        return True

    def remove_book(self, isbn: str):
        if isbn not in self.books:
            print(f"Книга с ISBN {isbn} не найдена.")
            return False
        if not self.books[isbn].is_available:
            print("Нельзя удалить книгу, пока она выдана.")
            return False
        del self.books[isbn]
        print(f"Книга с ISBN {isbn} удалена.")
        return True

    def register_reader(self, reader_id: str, name: str):
        if reader_id in self.readers:
            print(f"Читатель с ID {reader_id} уже зарегистрирован.")
            return False
        self.readers[reader_id] = Reader(reader_id, name)
        print(f"Читатель '{name}' зарегистрирован.")
        return True

    def issue_book(self, isbn: str, reader_id: str):
        if isbn not in self.books:
            print("Книга не найдена.")
            return False
        if reader_id not in self.readers:
            print("Читатель не зарегистрирован.")
            return False
        book = self.books[isbn]
        if not book.is_available:
            print("Книга уже выдана.")
            return False
        book.is_available = False
        book.borrowed_by = reader_id
        self.borrowed[isbn] = reader_id
        print(f"Книга '{book.title}' выдана читателю {self.readers[reader_id].name}.")
        return True

    def return_book(self, isbn: str):
        if isbn not in self.books:
            print("Книга не найдена.")
            return False
        book = self.books[isbn]
        if book.is_available:
            print("Книга не была выдана.")
            return False
        book.is_available = True
        reader_id = book.borrowed_by
        book.borrowed_by = None
        del self.borrowed[isbn]
        print(f"Книга '{book.title}' возвращена читателем {self.readers[reader_id].name}.")
        return True

    def list_books(self):
        if not self.books:
            print("Библиотека пуста.")
            return
        print("\n--- Список книг ---")
        for book in self.books.values():
            print(book)

    def list_readers(self):
        if not self.readers:
            print("Нет зарегистрированных читателей.")
            return
        print("\n--- Список читателей ---")
        for reader in self.readers.values():
            print(reader)

    def list_borrowed(self):
        if not self.borrowed:
            print("Нет выданных книг.")
            return
        print("\n--- Выданные книги ---")
        for isbn, reader_id in self.borrowed.items():
            book = self.books[isbn]
            reader = self.readers[reader_id]
            print(f"{book.title} → {reader.name}")