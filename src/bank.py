class Bank:
    def __init__(self, bank_name, swift_code):
        self.bank_name = bank_name
        self.swift_code = swift_code
        self.accounts = {}
    def __str__(self):
        return f"Bank Name: {self.bank_name} ---- Swift code: {self.swift_code}"
    def add_customer(self, customer):
        for account in customer.accounts.values():
            self.accounts[account.account_id] = account
    