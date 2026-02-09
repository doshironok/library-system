class Book:
    def __init__(self, title: str, author: str, isbn: str):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True
        self.borrowed_by = None  # ID читателя

    def __str__(self):
        status = "Доступна" if self.is_available else f"Выдана ({self.borrowed_by})"
        return f"[{self.isbn}] {self.title} — {self.author} ({status})"


class Reader:
    def __init__(self, reader_id: str, name: str):
        self.reader_id = reader_id
        self.name = name

    def __str__(self):
        return f"{self.reader_id}: {self.name}"