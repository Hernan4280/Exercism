import re

class PhoneNumber:
    def __init__(self, number: str):
        self.number = number

    @property
    def number(self) -> str:
        return self._number

    @number.setter
    def number(self, value: str):
        cleaned = self._clean_and_check_chars(value)
        self._validate_digits(cleaned)
        self._number = cleaned[-10:]

    def _clean_and_check_chars(self, value: str) -> str:

        cleaned = re.sub(r"[()\-\.\s]", "", value)

        if cleaned.startswith("+"):
            cleaned = cleaned[1:]

        if re.search(r"[a-zA-Z]", cleaned):
            raise ValueError("letters not permitted")

        if not cleaned.isdigit():
            raise ValueError("punctuations not permitted")

        return cleaned

    def _validate_digits(self, digits: str) -> None:
        length = len(digits)

        if length < 10:
            raise ValueError("must not be fewer than 10 digits")
        if length > 11:
            raise ValueError("must not be greater than 11 digits")
        if length == 11 and digits[0] != "1":
            raise ValueError("11 digits must start with 1")

        area_first = digits[-10]
        exchange_first = digits[-7]

        if area_first == "0":
            raise ValueError("area code cannot start with zero")
        if area_first == "1":
            raise ValueError("area code cannot start with one")
        if exchange_first == "0":
            raise ValueError("exchange code cannot start with zero")
        if exchange_first == "1":
            raise ValueError("exchange code cannot start with one")
            
    @property
    def area_code(self) -> str:
        return self._number[-10:-7]

    def pretty(self) -> str:
        return f"({self._number[-10:-7]})-{self._number[-7:-4]}-{self._number[-4:]}"
