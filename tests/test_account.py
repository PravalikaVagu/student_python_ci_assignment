import pytest

from student_account import BankAccount


def test_account_initialization():
    account = BankAccount("Alice", 100)

    assert account.owner == "Alice"
    assert account.balance == 100.0
    assert account.transaction_count == 0


def test_default_balance():
    account = BankAccount("Alice")

    assert account.balance == 0.0
    assert account.transaction_count == 0


def test_empty_owner_is_rejected():
    with pytest.raises(ValueError, match="Owner name cannot be empty"):
        BankAccount("   ")


def test_negative_opening_balance_is_rejected():
    with pytest.raises(ValueError, match="Opening balance cannot be negative"):
        BankAccount("Alice", -10)


def test_deposit_increases_balance():
    account = BankAccount("Alice", 100)

    assert account.deposit(50) == 150
    assert account.balance == 150
    assert account.transaction_count == 1


def test_deposit_rejects_zero_amount():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.deposit(0)


def test_deposit_rejects_negative_amount():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.deposit(-25)


def test_withdraw_decreases_balance():
    account = BankAccount("Alice", 100)

    assert account.withdraw(40) == 60
    assert account.balance == 60
    assert account.transaction_count == 1


def test_withdraw_rejects_insufficient_funds():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(101)

    assert account.balance == 100
    assert account.transaction_count == 0


def test_withdraw_rejects_invalid_amount():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.withdraw(0)


def test_transfer_moves_money_between_accounts():
    source = BankAccount("Alice", 100)
    target = BankAccount("Bob", 25)

    assert source.transfer_to(target, 40) == 60
    assert source.balance == 60
    assert target.balance == 65
    assert source.transaction_count == 1
    assert target.transaction_count == 1


def test_transfer_rejects_invalid_target():
    account = BankAccount("Alice", 100)

    with pytest.raises(TypeError, match="Target must be a BankAccount"):
        account.transfer_to("not an account", 20)


def test_transfer_rejects_invalid_amount():
    source = BankAccount("Alice", 100)
    target = BankAccount("Bob", 25)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        source.transfer_to(target, 0)

    assert source.balance == 100
    assert target.balance == 25


def test_monthly_interest():
    account = BankAccount("Alice", 1200)

    interest = account.monthly_interest(0.12)

    assert interest == 12.0
    assert account.balance == 1212.0
    assert account.transaction_count == 1


def test_monthly_interest_rejects_negative_rate():
    account = BankAccount("Alice", 1000)

    with pytest.raises(ValueError, match="Annual rate cannot be negative"):
        account.monthly_interest(-0.01)

    assert account.balance == 1000
    assert account.transaction_count == 0


def test_statement_for_account_without_transactions():
    account = BankAccount("Alice", 100)

    assert account.statement() == (
        "Owner: Alice\n"
        "Balance: 100.00\n"
        "Transactions: 0\n"
        "No transactions."
    )


def test_statement_includes_transaction_count():
    account = BankAccount("Alice", 100)

    account.deposit(50)
    account.withdraw(20)

    statement = account.statement()

    assert "Owner: Alice" in statement
    assert "Balance: 130.00" in statement
    assert "Transactions: 2" in statement
