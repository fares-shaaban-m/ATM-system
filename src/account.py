import uuid
from screen import Screen
from card import Card


class Account:
    def __init__(self, id,  customer, balance=0):
        self.account_id = id
        self.linked_card = None
        self.balance = balance
        self.transactions = []
        self.customer = customer
        self.screen = Screen()
    
    def link_card(self, card: Card):
        self.linked_card = card
        card.linked_account = self
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
    def get_transaction_history(self):
        if not self.transactions:
            self.screen.show_message("No transactions available")
            return
        self.screen.show_message("Transactions: ")
        for transaction in self.transactions:
            self.screen.show_message(transaction)
