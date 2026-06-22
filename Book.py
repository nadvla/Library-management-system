class Book:
    def __init__(self, title, author, isbn, publisher, pages, quantity):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.publisher = publisher
        self.pages = pages
        self.quantity = quantity
        self.reservations = []
    def __str__(self):
        return f" Tytuł: {self.title}, Autor: {self.author}, ISBN: {self.isbn}, Wydawnictwo: {self.publisher}, Liczba stron: {self.pages}, Ilość kopii: {self.quantity}"
