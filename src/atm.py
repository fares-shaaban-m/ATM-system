from screen import Screen
from validator import Validator
from handlers import *

class CardReader:
    def __init__(self, bank):
        self.screen = Screen()
        self.validate = Validator(bank)
        self.atm = AtmInterface(bank)
    def insert_card(self, card):
        trails = 3
        while True:
            card_pin = self.screen.take_input("Enter your PIN: ", secure=True)
            if card.validate_pin(card_pin) and self.validate.authenticate(card, card_pin):
                self.screen.refresh_screen()
                self.atm.display_main_menu(card.linked_account)
                break
            else:
                trails -= 1
                if trails == 0:
                    self.atm.quit()
                self.screen.show_message(f"Wrong PIN, {trails} trails left.")
                self.screen.refresh_screen(pause=True)


class AtmInterface:
    def __init__(self, bank):
        self.bank = bank
        self.screen = Screen()
        self.validate = Validator(bank)
        self.deposit_handler = DepositHandler(self.screen, self.validate)
        self.withdraw_handler = WithdrawHandler(self.screen, self.validate)
        self.balance_inquiry_handler = BalanceInquiryHandler(self.screen, self.validate)
        self.transaction_viewer = TransactionViewer(self.screen)
        self.change_pin = ChangePinHandler(self.screen)
        self.transfer_to_account = TransferToAccountHandler(self.screen, self.validate, self.bank)
        self.input_handler = InputHandler(self.screen, self.validate)
    
    def display_main_menu(self, account):
        self.screen.show_message(f"Welcome MR.{account.customer.name}")
        menu_message = """Options:
1.Deposit
2.Withdraw
3.Balance Inquiry
4.View transactions
5.Change PIN
6.Transfer to another account
7.Quit
Enter your choice: """    
        while True:
            choice = self.screen.take_input(menu_message)
            self.apply_operation(choice, account)

    def quit(self):
        print("Card Ejecting...\nGoodbye")
        exit()
    def apply_operation(self, choice, account):
        self.screen.refresh_screen()
        match choice:
            case "1":
                self.deposit_handler.handle(account)
            case "2":
                self.withdraw_handler.handle(account)
            case "3":
                self.balance_inquiry_handler.handle(account)
            case "4":
                self.transaction_viewer.handle(account)
            case "5":
                self.change_pin.handle(account)
            case "6":
                self.transfer_to_account.handle(account)
            case "7":
                self.quit()
            case _:
                self.screen.show_message("Invalid choice")
        self.screen.refresh_screen(pause=True)

