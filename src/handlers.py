from validator import InvalidAmountError
from Transactions import *
from account import Account
from screen import Screen
from bank import Bank

class InputHandler:
    def __init__(self, screen, validator):
        self.screen = screen
        self.validator = validator
    def amount_taker(self, transaction_type):
        while True:
            amount = self.screen.take_input(f"Enter the {transaction_type} amount: ")
            try: 
                self.validator.validate_input(amount) 
                return float(amount)
            except InvalidAmountError as e:
                self.screen.show_message(str(e))
                self.screen.refresh_screen(pause=True)

class DepositHandler:
    def __init__(self, screen, validator):
        self.screen = screen
        self.input_handler = InputHandler(self.screen, validator)
    def handle(self,  account):
        deposit_amount = self.input_handler.amount_taker(TransactionType.DEPOSIT.value)
        if deposit_amount:
            transaction = DepositTransaction()
            message = transaction.execute(account, deposit_amount)
            self.screen.show_message(message) 

class WithdrawHandler:
    def __init__(self, screen, validator):
        self.screen = screen
        self.input_handler = InputHandler(self.screen, validator)  
    def handle(self,  account):
        withdraw_amount = self.input_handler.amount_taker(TransactionType.WITHDRAW.value)
        if withdraw_amount:
            transaction = WithdrawTransaction()
            message = transaction.execute(account, withdraw_amount)
            self.screen.show_message(message)  
 
class BalanceInquiryHandler:
    def __init__(self, screen, validator):
        self.screen = screen
        self.input_handler = InputHandler(self.screen, validator)
    def handle(self, account):
        transaction = BalanceInquiryTransaction()
        message = transaction.execute(account)
        self.screen.show_message(message)  

class TransactionViewer:
    def __init__(self, screen):
        self.screen = screen
    def handle(self, account: Account):
        account.get_transaction_history()

class ChangePinHandler:
    def __init__(self, screen: Screen):
        self.screen = screen
    def handle(self, account: Account):
        old_pin = self.screen.take_input("Enter old pin: ", secure=True)
        if account.linked_card.validate_pin(old_pin):
            new_pin = self.screen.take_input("Enter new pin: ", secure=True)
            confirm_pin = self.screen.take_input("Confirm your pin: ", secure=True)
            if new_pin != confirm_pin:
                self.screen.show_message("Operation failed, pins do not match")
                return
            account.linked_card.set_pin(new_pin)
            self.screen.show_message("PIN changed successfully.")
        else:
            self.screen.show_message("Wrong PIN")

class TransferToAccountHandler:
    def __init__(self, screen, validator, bank: Bank):
        self.screen = screen
        self.input_handler = InputHandler(self.screen, validator)
        self.bank = bank
    def handle(self, account: Account):
        transfer_amount = self.input_handler.amount_taker(TransactionType.TRANSFER_TO_ACCOUNT.value)
        if transfer_amount and account.balance >= transfer_amount:
            destination_id = self.screen.take_input("Enter the destination account ID: ")
            destination = self.bank.accounts.get(destination_id)
            if destination:
                transaction = TransferToAccountTransaction()
                message = transaction.execute(transfer_amount, account, destination)
                self.screen.show_message(message)
            else:
                self.screen.show_message("Destination account not found")
        else:
           self.screen.show_message("Invalid amount")
