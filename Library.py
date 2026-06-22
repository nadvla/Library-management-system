from Book import Book
from Reader import Reader
from Exceptions import *
from datetime import datetime, timedelta
import uuid

class Library:
    MAX_DAYS = 14
    FINE_PER_DAY = 5

    def __init__(self):
        self.books = []
        self.readers = []
        self.loans = []
        self.history = []

    def add_book(self):
        print("Dodawanie książki:")
        title = input("Tytuł: ")
        author = input("Autor: ")
        isbn = input("ISBN: ")
        publisher = input("Wydawnictwo: ")
        pages = int(input("Liczba stron: "))
        quantity = int(input("Liczba kopii: "))

        existing_book = None
        for book in self.books:
            if book.isbn == isbn:
                existing_book = book
                break

        if existing_book:
            existing_book.quantity += quantity
            print(
                f"Zaktualizowano istniejącą książkę: dodano {quantity} egzemplarzy. Teraz dostępnych: {existing_book.quantity}")
        else:
            new_book = Book(title, author, isbn, publisher, pages, quantity)
            self.books.append(new_book)
            print("Dodano nową książkę do biblioteki")

    def remove_book(self):
        isbn = input("Podaj ISBN książki do usunięcia: ")

        try:
            quantity_to_remove = int(input("Podaj ilość egzemplarzy do usunięcia: "))
            if quantity_to_remove < 1:
                print("Podaj liczbę większą od 0")
                return
        except ValueError:
            print("Podano niepoprawną wartość liczbową")
            return

        for book in self.books:
            if book.isbn == isbn:
                if quantity_to_remove >= book.quantity:
                    self.books.remove(book)
                    print(f"Usunięto wszystkie egzemplarze książki: '{book.title}'.")
                else:
                    book.quantity -= quantity_to_remove
                    print(
                        f"Usunięto {quantity_to_remove} egzemplarzy książki pt.: '{book.title}'\n Pozostała ilość egzemplarzy: {book.quantity}")
                return
        raise BookNotFoundError("Nie znaleziono książki o podanym ISBN")  # 1

    def edit_book(self):
        isbn = input("ISBN książki do edycji: ")
        for book in self.books:
            if book.isbn == isbn:
                new_title = input(f"Tytuł ({book.title}): ") or book.title
                new_author = input(f"Autor ({book.author}): ") or book.author
                new_publisher = input(f"Wydawnictwo ({book.publisher}): ") or book.publisher
                new_pages = input(f"Liczba stron ({book.pages}): ") or book.pages
                new_quantity = input(f"Ilość kopii ({book.quantity}): ") or book.quantity

                book.title = new_title
                book.author = new_author
                book.publisher = new_publisher
                try:
                    book.pages = int(new_pages)
                    book.quantity = int(new_quantity)
                except ValueError:
                    print("Błędne dane liczby stron lub ilości egzemplarzy")
                    return
                print("Książka zaktualizowana")
                return
        raise BookNotFoundError("Nie znaleziono książki o podanym ISBN") #2

    def list_books(self):
        if not self.books:
            raise BookNotFoundError("Nie znaleziono książek") #3
        for b in self.books:
            print(b)

    def add_reader(self):
        reader_uid = str(uuid.uuid4())
        first_name = input("Imię: ")
        last_name = input("Nazwisko: ")
        address = input("Adres: ")
        phone = input("Numer telefonu: ")

        reader = Reader(reader_uid, first_name, last_name, address, phone)
        self.readers.append(reader)
        print("Czytelnik dodany")
        print(
            f"Dane czytelnika:\nID: {reader.reader_uid}\nImię: {reader.first_name}\nNazwisko: {reader.last_name}\nAdres: {reader.address}\nTelefon: {reader.phone}")

    def remove_reader(self):
        reader_uid = input("Numer czytelnika do usunięcia: ")
        for r in self.readers:
            if r.reader_uid == reader_uid:
                self.readers.remove(r)
                print("Czytelnik usunięty")
                return
        raise ReaderNotFoundError("Nie znaleziono czytelnika") #4

    def edit_reader(self):
        reader_uid = input("Numer czytelnika do edycji: ")
        for r in self.readers:
            if r.reader_uid == reader_uid:
                new_first = input(f"Imię ({r.first_name}): ") or r.first_name
                new_last = input(f"Nazwisko ({r.last_name}): ") or r.last_name
                new_address = input(f"Adres ({r.address}): ") or r.address
                new_phone = input(f"Telefon ({r.phone}): ") or r.phone
                r.first_name = new_first
                r.last_name = new_last
                r.address = new_address
                r.phone = new_phone
                print("Czytelnik zaktualizowany")
                return
        raise ReaderNotFoundError("Nie znaleziono czytelnika") #5

    def list_readers(self):
        if not self.readers:
            raise ReaderNotFoundError("Nie znaleziono czytelnikow") #6
        for r in self.readers:
            print(r)

    def borrow_book(self):
        reader_uid = input("Numer czytelnika: ")
        isbn = input("ISBN książki do wypożyczenia: ")

        reader = next((r for r in self.readers if r.reader_uid == reader_uid), None)
        if not reader:
            raise ReaderNotExistError("Czytelnik nie istnieje") #7

        book = next((b for b in self.books if b.isbn == isbn), None)
        if not book:
            raise BookNotFoundError("Nie znaleziono książek") #8

        if book.quantity < 1:
            raise CopiesNotFoundError("Brak dostępnych egzemplarzy") #9
        book.quantity -= 1
        loan = {
            'reader_uid': reader_uid,
            'isbn': isbn,
            'date': datetime.now().strftime("%Y-%m-%d")
        }

        self.loans.append(loan)
        print(f"Wypożyczono: {book.title} czytelnikowi {reader.first_name} {reader.last_name}")
        self.add_history(reader_uid, book.title, 'wypożyczenie')

    def return_book(self):
        reader_uid = input("Numer czytelnika: ")
        isbn = input("ISBN książki do zwrotu: ")

        for loan in self.loans:
            if loan['reader_uid'] == reader_uid and loan['isbn'] == isbn:
                self.loans.remove(loan)
                book = next((b for b in self.books if b.isbn == isbn), None)
                if book:
                    book.quantity += 1
                    title = book.title
                else:
                    title = "nieznana książka"
                print("Książka została zwrócona")
                self.add_history(reader_uid, title, 'zwrot')

                return
        raise LoanNotFoundError("Nie znaleziono takiego wypożyczenia") #10

    def list_loans(self):
        if not self.loans:
            raise LoanNotFoundError("Brak aktywnych wypożyczeń") #11
        for loan in self.loans:
            reader = next((r for r in self.readers if r.reader_uid == loan['reader_uid']), None)
            book = next((b for b in self.books if b.isbn == loan['isbn']), None)
            if reader and book:
                print(f"{reader.first_name} {reader.last_name} wypożyczył '{book.title}' dnia {loan['date']}")

    def check_fines(self):
        today = datetime.now()
        has_fines = False

        for loan in self.loans:
            loan_date = datetime.strptime(loan['date'], "%Y-%m-%d")
            days_borrowed = (today - loan_date).days

            if days_borrowed > self.MAX_DAYS:
                fine = days_borrowed * self.FINE_PER_DAY

                reader = next((r for r in self.readers if r.reader_uid == loan['reader_uid']), None)
                book = next((b for b in self.books if b.isbn == loan['isbn']), None)

                if reader and book:
                    print(f"Czytelnik {reader.first_name} {reader.last_name} przetrzymał {book.title} o {days_borrowed} dni. Opłata: {fine:.2f} zł")
                    has_fines = True

        if not has_fines:
            raise FinesNotFoundError("Brak zaległości") #12

    def list_available_books(self):
        print("Książki dostępne w bibliotece:")
        if not self.books:
            raise BookNotFoundError("Brak książek w bibliotece") #13
        for book in self.books:
            print(f"Tytuł: {book.title}, ISBN: {book.isbn}, Autor: {book.author}, Dostępnych egzemplarzy: {book.quantity}")

    def list_borrowed_books(self):
        print("Wypożyczone książki:")
        if not self.loans:
            raise LoanNotFoundError("Brak wypożyczonych książek") #14
        for loan in self.loans:
            reader = next((r for r in self.readers if r.reader_uid == loan['reader_uid']), None)
            book = next((b for b in self.books if b.isbn == loan['isbn']), None)
            if reader and book:
                print(f"Tytuł: {book.title}, ISBN: {book.isbn}, wypożyczona przez {reader.first_name} {reader.last_name} dnia {loan['date']}")

    def reserve_book(self):
        reader_uid = input("Numer czytelnika: ")
        isbn = input("ISBN książki do rezerwacji: ")

        reader = next((r for r in self.readers if r.reader_uid == reader_uid), None)
        book = next((b for b in self.books if b.isbn == isbn), None)

        if not reader:
            raise ReaderNotFoundError("Nie ma takiego czytelnika") #15
        if not book:
            raise BookNotFoundError("Nie ma takiej książki") #16

        if book.quantity > 0:
            print("Książka jest dostępna, możesz ją od razu wypożyczyć, a nie rezerwować")
            return

        if not hasattr(book, 'reservations'):
            book.reservations = []

        if reader_uid in book.reservations:
            print("Już masz tę książkę zarezerwowaną")
            return

        book.reservations.append(reader_uid)
        print(f"Zarezerwowano książkę '{book.title}' dla czytelnika {reader.first_name} {reader.last_name}")
        self.add_history(reader_uid, book.title, 'rezerwacja')

    def list_reservations(self):
        print("Lista rezerwacji książek:")
        has_reservations = False
        for book in self.books:
            if hasattr(book, 'reservations') and book.reservations:
                has_reservations = True
                print(f" Tytuł: {book.title}, ISBN: {book.isbn} zarezerwowana przez:")
                for rid in book.reservations:
                    reader = next((r for r in self.readers if r.reader_uid == rid), None)
                    if reader:
                        print(f" {reader.first_name} {reader.last_name}, ID: {rid})")
        if not has_reservations:
            raise LoanNotFoundError("Brak rezerwacji") #17

    def extend_loan(self):
        reader_uid = input("Podaj numer czytelnika: ")
        isbn = input("Podaj ISBN książki do przedłużenia: ")

        loan = next((l for l in self.loans if l['reader_uid'] == reader_uid and l['isbn'] == isbn), None)
        if not loan:
            raise LoanNotFoundError("Nie znaleziono wypożyczenia tej książki przez tego czytelnika") #18

        book = next((b for b in self.books if b.isbn == isbn), None)
        if not book:
            raise BookNotExistError("Książka nie istnieje") #19

        if hasattr(book, 'reservations') and book.reservations:
            raise BookAlreadyBorrowedError("Nie można przedłużyć wypożyczenia, ponieważ są rezerwacje na tę książkę") #20

        old_date = datetime.strptime(loan['date'], "%Y-%m-%d")
        new_date = old_date + timedelta(days=self.MAX_DAYS)
        loan['date'] = new_date.strftime("%Y-%m-%d")

        print(f"Wypożyczenie książki '{book.title}' zostało przedłużone do {loan['date']}")
        self.add_history(reader_uid, book.title, 'przedłużenie')

    def add_history(self, reader_uid, title, operation):
        today = datetime.now().strftime("%Y-%m-%d")
        self.history.append({
            'reader_uid': reader_uid,
            'date': today,
            'operation': operation,
            'title': title
        })

    def show_history(self):
        if not self.history:
            raise HistoryNotFoundError("Brak historii operacji") #21
        for record in self.history:
            print(f" Data operacji: {record['date']}, Czytelnik {record['reader_uid']} wykonał {record['operation']} na książce {record['title']}")
