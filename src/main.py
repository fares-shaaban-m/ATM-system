from bank import Bank
from customer import Customer
from account import Account
from card import Card
from atm import * 

if __name__ == "__main__":
    
    bank1 = Bank("HSBC", "HSBCGXXX")

    # Create a customer
    customer1 = Customer("Fares Shaaban", "+201274688848")
    customer2 = Customer("Ahmed Shaaban", "+201270785481")

    # Create a card and account
    account1 = Account("1234", customer1, balance=500)
    account2 = Account("5678", customer2, balance=0)
    card1 = Card("2004")
    account1.link_card(card1)
    card2 = Card("2005")
    account2.link_card(card2)
    

    # Add customer and account to the bank
    customer1.add_account(account1)
    bank1.add_customer(customer1)
    customer2.add_account(account2)
    bank1.add_customer(customer2)
    # Create ATM
    atm1 = AtmInterface(bank1)
    read_card1 = CardReader(bank1)

    # Start ATM
    read_card1.insert_card(card1)


