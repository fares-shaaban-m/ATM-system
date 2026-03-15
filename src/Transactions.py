from enum import Enum
from abc import ABC, abstractmethod
from datetime import datetime
from validator import *
import uuid
from account import Account


class TransactionType(Enum):
    DEPOSIT = "Deposit"
    WITHDRAW = "Withdraw"
    BALANCE_INQUIRY = "Balance inquiry"
    TRANSFER_TO_ACCOUNT = "Transfer to account"

class Transaction(ABC):
    def __init__(self, transaction_type):
        self.__id = str(uuid.uuid4())[:10]
        self.date = (datetime.now()).strftime("%A, %B %d, %Y - %I:%M:%S %p")
        self.amount = 0
        self.transaction_type = transaction_type
        self.validate = Validator(None)
    def __str__(self):
        return f"[{self.date}] {self.transaction_type} - Amount: {self.amount:.2f}"


    @abstractmethod
    def execute(self):
        pass
    @property
    def get_id(self):
        return self.__id

class DepositTransaction(Transaction):
    def __init__(self):
        super().__init__(TransactionType.DEPOSIT.value)
    def execute(self, account,  deposit_amount):
        try:
            self.validate.validate_input(deposit_amount)
            self.amount = deposit_amount
            account.balance += deposit_amount
            account.add_transaction(self)
            return (f"Successfull {self.transaction_type}\nNew balance: {account.balance}")
        except InvalidAmountError as e:
            return str(e)

class WithdrawTransaction(Transaction):
    def __init__(self):
        super().__init__(TransactionType.WITHDRAW.value)
    def execute(self, account,  withdraw_amount):
        try: 
            self.validate.validate_input(withdraw_amount) 
            
            if not self.handle_withdraw_amount(account, withdraw_amount):
                return "Insufficient funds"
            
            self.amount = withdraw_amount
            account.balance -= withdraw_amount
            account.add_transaction(self)
            return (f"Successfull {self.transaction_type}\nNew balance: {account.balance}")

        except InvalidAmountError as e:
            return str(e)
        

    @staticmethod
    def handle_withdraw_amount(account, withdraw_amount):
        return 0 < withdraw_amount <= account.balance

class BalanceInquiryTransaction(Transaction):
    def __init__(self):
        super().__init__(TransactionType.BALANCE_INQUIRY.value)
    def execute(self, account):
        self.amount = account.balance
        account.add_transaction(self)
        return f"Current balance: {self.amount}"

class TransferToAccountTransaction(Transaction):
    def __init__(self):
        super().__init__(TransactionType.TRANSFER_TO_ACCOUNT.value)
    def execute(self, amount,  account: Account,  destination: Account):
        try:
            self.validate.validate_input(amount)
            self.amount = amount
            account.balance -= amount
            destination.balance += amount
            account.add_transaction(self)
            destination.add_transaction(self)
            return (f"Successfull {self.transaction_type} Transaction \nNew balance: {account.balance}")
        except InvalidAmountError as e:
            return str(e)