class Reader:
    def __init__(self, reader_uid, first_name, last_name, address, phone):
        self.reader_uid = reader_uid
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.phone = phone

    def __str__(self):
        return f"Unikalny numer czytelnika: {self.reader_uid}, Imię: {self.first_name}, Nazwisko: {self.last_name}, Adres: {self.address}, Numer telefonu: {self.phone}"
