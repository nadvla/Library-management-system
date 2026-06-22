class ReaderNotFoundError(Exception):
    "ReaderNotFoundError"
    pass

class ReaderNotExistError(Exception):
    "ReaderNotExistError"
    pass

class BookNotFoundError(Exception):
    "BookNotFoundError"
    pass

class BookNotExistError(Exception):
    "BookNotExistError"
    pass

class BookAlreadyBorrowedError(Exception):
    "BookAlreadyBorrowedError"
    pass

class CopiesNotFoundError(Exception):
    "CopiesNotFoundError"
    pass

class LoanNotFoundError(Exception):
    "LoanNotFoundError"
    pass

class FinesNotFoundError(Exception):
    "FinesNotFoundError"
    pass

class HistoryNotFoundError(Exception):
    "HistoryNotFoundError"
    pass

class InvalidInputError(Exception):
    "InvalidInputError"
    pass
