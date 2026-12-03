class Luhn:
    def __init__(self, card_num: str):
        self.card_num = card_num

    def valid(self) -> bool:
        
        cleaned = self.card_num.replace(" ", "")
        if not cleaned.isdigit() or len(cleaned) < 2:
            return False
        
        total = 0
        
        for idx, char in enumerate(reversed(cleaned)):
            digit = int(char)
            if idx % 2 == 1:
                doubled = digit * 2
                total += doubled - 9 if doubled > 9 else doubled
            else:
                total += digit

        return total % 10 == 0
