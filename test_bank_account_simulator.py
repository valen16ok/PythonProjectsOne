import pytest
from bank_account_simulator import BankAccount, InsufficientFundsError, NegativeDepositError, NegativeWithdrawalError, InvalidAmountZeroError

@pytest.fixture()
def account():
    return BankAccount("Valentine")

def test_withdraw_for_insufficient_funds(account):
    account.deposit(400)
    with pytest.raises(InsufficientFundsError):
        account.withdraw(500)
    assert account.balance == 400

def test_withdraw_exact_balance(account):
    account.deposit(400)
    account.withdraw(400)
    assert account.balance == 0

def test_negative_deposit(account):
    with pytest.raises(NegativeDepositError):
        account.deposit(-1800)

def test_negative_withdraw(account):
    account.deposit(20)
    with pytest.raises(NegativeWithdrawalError):
        account.withdraw(-50)
    assert account.balance == 20

def test_deposit(account):
    account.deposit(50)
    assert account.balance == 50

def test_deposit_and_withdrawal(account):
    account.deposit(50)
    account.withdraw(20)

    assert account.balance == 30

def test_deposit_zero(account):
    with pytest.raises(InvalidAmountZeroError):
        account.deposit(0)
    assert account.balance == 0

def test_withdraw_zero(account):
    account.deposit(20)
    with pytest.raises(InvalidAmountZeroError):
        account.withdraw(0)
    assert account.balance == 20

