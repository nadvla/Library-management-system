from Exceptions import InvalidInputError
from Library import Library

class Interface:
    def __init__(self):
        self.library = Library()

    def menu(self):
        print("ZARZĄDZANIE BIBLIOTEKĄ")
        print("1. Zarzadzanie ksiazkami")
        print("2. Zarzadzanie czytelnikami")
        print("3. Wypozyczanie/Zwracanie/Rezerwacje ksiazek")
        print("4. Przegladaj dostepne/wypozyczone ksiazki")
        print("5. Historia czytelnika")
        print("6. Opłaty")
        print("Q - Wyjscie")

    def run(self) -> None:
        while True:
            self.menu()
            choice = input("Wybierz opcje: ")

            try:
                if choice == "1":
                    self.manage_books()
                elif choice == "2":
                    self.manage_readers()
                elif choice == "3":
                    self.manage_loans()
                elif choice == "4":
                    self.show_books()
                elif choice == "5":
                    self.library.show_history()
                elif choice == "6":
                    self.library.check_fines()
                elif choice == "Q":
                    print("WYJSCIE...")
                    break
                else:
                    raise InvalidInputError("Nieprawidłowe dane")
            except Exception as e:
                print(e)    

    def manage_books(self) -> None:
        print("ZARZĄDZANIE KSIĄŻKAMI")
        print("1. Dodaj książkę")
        print("2. Edytuj książkę")
        print("3. Usuń książkę")
        print("4. Pokaż wszystkie książki")
        print("R. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == '1':
            self.library.add_book()
        elif choice == '2':
            self.library.edit_book()
        elif choice == '3':
            self.library.remove_book()
        elif choice == '4':
            self.library.list_books()

    def manage_readers(self) -> None:
        print("ZARZĄDZANIE CZYTELNIKAMI")
        print("1. Dodaj czytelnika")
        print("2. Edytuj czytelnika")
        print("3. Usuń czytelnika")
        print("4. Pokaż wszystkich czytelników")
        print("R. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == '1':
            self.library.add_reader()
        elif choice == '2':
            self.library.edit_reader()
        elif choice == '3':
            self.library.remove_reader()
        elif choice == '4':
            self.library.list_readers()

    def manage_loans(self) -> None:
        print("WYPOŻYCZANIE/ZWRACANIE/REZERWACJE KSIĄŻEK")
        print("1. Wypożycz książkę")
        print("2. Zwróć książkę")
        print("3. Przedłuż wypożyczenie")
        print("4. Zarezerwuj ksiazke")
        print("R. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == '1':
            self.library.borrow_book()
        elif choice == '2':
            self.library.return_book()
        elif choice == '3':
            self.library.extend_loan()
        elif choice == '4':
            self.library.reserve_book()

    def show_books(self) -> None:
        print("WYSWIETLANIE DOSTEPNYCH/WYPOZYCZONYCH KSIĄŻEK")
        print("1. Przegladaj dostepne ksiazki")
        print("2. Przegladaj wypozyczone ksiazki")
        print("R. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == '1':
            self.library.list_available_books()
        elif choice == '2':
            self.library.list_borrowed_books()
