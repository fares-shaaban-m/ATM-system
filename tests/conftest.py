import sys
import os

# Add src/ to the Python path so tests can import project modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from customer import Customer
from account import Account
from card import Card
from bank import Bank
from validator import Validator


@pytest.fixture
def customer():
    """A sample customer."""
    return Customer("Fares Shaaban", "+201270253848")


@pytest.fixture
def account(customer):
    """An account with a 500 starting balance, owned by `customer`."""
    return Account("ACC-001", customer, balance=500)


@pytest.fixture
def card():
    """A card with PIN '2004'."""
    return Card("2004")


@pytest.fixture
def linked_account(account, card):
    """An account that already has a card linked to it."""
    account.link_card(card)
    return account


@pytest.fixture
def bank(customer, linked_account):
    """A bank with one registered customer/account."""
    b = Bank("HSBC", "HSBCGXXX")
    customer.add_account(linked_account)
    b.add_customer(customer)
    return b


@pytest.fixture
def validator(bank):
    """A Validator bound to `bank`."""
    return Validator(bank)
