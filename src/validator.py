from screen import Screen
from card import Card

class InvalidAmountError(Exception):
    pass

class Validator:
    def __init__(self, bank):
        self.screen = Screen()
        self.bank = bank
    def validate_input(self, amount):
        try:
            amount = float(amount)
            if amount <= 0:
                raise InvalidAmountError(f"Invalid amount: {amount}, Must be greater than 0")
            return True
        except (ValueError, TypeError):
            raise InvalidAmountError("Amount must be a valid number")
    def authenticate(self, card: Card, entered_pin):
        for account in self.bank.accounts.values():
            if (
                account.linked_card.card_num and
                account.linked_card.card_num == card.card_num and
                account.linked_card.get_pin() == entered_pin 
                ):
                    return True
        return False

