import pytest
from Transactions import (
    DepositTransaction,
    WithdrawTransaction,
    BalanceInquiryTransaction,
    TransferToAccountTransaction,
)
from account import Account
from customer import Customer


# ── Helpers ──────────────────────────────────────────────────────────────────

@pytest.fixture
def source_account():
    """An account with 500 balance for transaction tests."""
    cust = Customer("Alice", "+201000000000")
    return Account("SRC", cust, balance=500)


@pytest.fixture
def dest_account():
    """A destination account with 0 balance."""
    cust = Customer("Bob", "+201111111111")
    return Account("DST", cust, balance=0)


# ── DepositTransaction ──────────────────────────────────────────────────────


class TestDepositTransaction:
    """Unit tests for DepositTransaction."""

    def test_successful_deposit(self, source_account):
        txn = DepositTransaction()
        result = txn.execute(source_account, 200)
        assert source_account.balance == 700
        assert "Successfull Deposit" in result
        assert "700" in result

    def test_deposit_adds_transaction(self, source_account):
        txn = DepositTransaction()
        txn.execute(source_account, 100)
        assert len(source_account.transactions) == 1

    def test_deposit_invalid_amount(self, source_account):
        txn = DepositTransaction()
        result = txn.execute(source_account, -50)
        assert "Invalid amount" in result or "Must be greater than 0" in result
        # Balance should be unchanged
        assert source_account.balance == 500

    def test_deposit_zero(self, source_account):
        txn = DepositTransaction()
        result = txn.execute(source_account, 0)
        assert "Invalid amount" in result or "Must be greater than 0" in result
        assert source_account.balance == 500

    def test_transaction_has_id(self):
        txn = DepositTransaction()
        assert txn.get_id is not None
        assert len(txn.get_id) == 10

    def test_transaction_str(self, source_account):
        txn = DepositTransaction()
        txn.execute(source_account, 100)
        text = str(txn)
        assert "Deposit" in text
        assert "100.00" in text


# ── WithdrawTransaction ─────────────────────────────────────────────────────


class TestWithdrawTransaction:
    """Unit tests for WithdrawTransaction."""

    def test_successful_withdraw(self, source_account):
        txn = WithdrawTransaction()
        result = txn.execute(source_account, 200)
        assert source_account.balance == 300
        assert "Successfull Withdraw" in result
        assert "300" in result

    def test_withdraw_adds_transaction(self, source_account):
        txn = WithdrawTransaction()
        txn.execute(source_account, 100)
        assert len(source_account.transactions) == 1

    def test_withdraw_insufficient_funds(self, source_account):
        txn = WithdrawTransaction()
        result = txn.execute(source_account, 9999)
        assert result == "Insufficient funds"
        assert source_account.balance == 500

    def test_withdraw_exact_balance(self, source_account):
        txn = WithdrawTransaction()
        result = txn.execute(source_account, 500)
        assert source_account.balance == 0
        assert "Successfull Withdraw" in result

    def test_withdraw_invalid_amount(self, source_account):
        txn = WithdrawTransaction()
        result = txn.execute(source_account, -10)
        assert "Invalid amount" in result or "Must be greater than 0" in result
        assert source_account.balance == 500

    def test_handle_withdraw_amount_within_balance(self, source_account):
        assert WithdrawTransaction.handle_withdraw_amount(source_account, 200) is True

    def test_handle_withdraw_amount_exceeds_balance(self, source_account):
        assert WithdrawTransaction.handle_withdraw_amount(source_account, 600) is False

    def test_handle_withdraw_amount_zero(self, source_account):
        assert WithdrawTransaction.handle_withdraw_amount(source_account, 0) is False


# ── BalanceInquiryTransaction ────────────────────────────────────────────────


class TestBalanceInquiryTransaction:
    """Unit tests for BalanceInquiryTransaction."""

    def test_returns_current_balance(self, source_account):
        txn = BalanceInquiryTransaction()
        result = txn.execute(source_account)
        assert result == "Current balance: 500"

    def test_adds_transaction(self, source_account):
        txn = BalanceInquiryTransaction()
        txn.execute(source_account)
        assert len(source_account.transactions) == 1


# ── TransferToAccountTransaction ─────────────────────────────────────────────


class TestTransferToAccountTransaction:
    """Unit tests for TransferToAccountTransaction."""

    def test_successful_transfer(self, source_account, dest_account):
        txn = TransferToAccountTransaction()
        result = txn.execute(200, source_account, dest_account)
        assert source_account.balance == 300
        assert dest_account.balance == 200
        assert "Successfull Transfer to account" in result

    def test_transfer_adds_transaction_to_both(self, source_account, dest_account):
        txn = TransferToAccountTransaction()
        txn.execute(100, source_account, dest_account)
        assert len(source_account.transactions) == 1
        assert len(dest_account.transactions) == 1

    def test_transfer_invalid_amount(self, source_account, dest_account):
        txn = TransferToAccountTransaction()
        result = txn.execute(-50, source_account, dest_account)
        assert "Invalid amount" in result or "Must be greater than 0" in result
        assert source_account.balance == 500
        assert dest_account.balance == 0
