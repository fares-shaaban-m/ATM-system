import uuid
class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.customer_id = str(uuid.uuid4())[4:12]
        self.accounts = {}
    def __str__(self):
        return f"Customer Name: {self.name}"
    def add_account(self, account):
        self.accounts[account.account_id] = account
    @staticmethod
    def is_valid_phone(new_phone):
        return new_phone.startswith("+20") and len(new_phone) == 12
    
    def update_contact_info(self, new_phone):
        if Customer.is_valid_phone(new_phone):
            self.phone = new_phone
            print("Contact info updated.")
        else:
            print("Invalid phone number.")
