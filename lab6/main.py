import unittest
from unittest.mock import Mock, MagicMock


# bank account
class BankAccount:
    def __init__(self, accountNum: str, balance: float = 0.0, dailyLimit: float = 100000.0):
        if balance < 0:
            raise ValueError("баланс не может быть отрицательным")
        self.accountNum = accountNum
        self.balance = balance
        self.dailyLimit = dailyLimit
        self.dailyWithdraw = 0.0
        self.transactions = []

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("сумма пополнения должна быть больше 0")
        self.balance += amount
        self.transactions.append(("deposit", amount))

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("сумма снятия должна быть больше 0")
        if amount > self.balance:
            raise ValueError("недостаточно средств")
        if self.dailyWithdraw + amount > self.dailyLimit:
            raise ValueError("превышен дневной лимит")
        self.balance -= amount
        self.dailyWithdraw += amount
        self.transactions.append(("withdraw", amount))

    def getBalance(self):
        return self.balance

    def getTransactions(self):
        return list(self.transactions)

def transfer(sender: BankAccount, receiver: BankAccount, amount: float):
    if sender.getBalance() < amount:
        raise ValueError("недостаточно средств")
    sender.withdraw(amount)
    receiver.deposit(amount)



# test
class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount("1", 25000.0)

    def test_correct_balance(self):
        account = BankAccount("2", 55000.0)
        balance = account.getBalance()
        self.assertEqual(balance, 55000.0)

    def test_default_balance(self):
        account = BankAccount("3")
        self.assertEqual(account.getBalance(), 0.0)

    def test_negative_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("4", -25.0)


    def test_deposit_success(self):
        self.account.deposit(100)
        self.assertEqual(self.account.getBalance(), 25100)

    def test_deposit_fail(self):
        for amount in [0, -1234, -345.6]:
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.account.deposit(amount)


    def test_correct_withdraw(self):
        self.account.withdraw(100)
        self.assertEqual(self.account.getBalance(), 24900)

    def test_fullbalance_withdraw(self):
        self.account.withdraw(23500)
        self.assertEqual(self.account.getBalance(), 1500)

    def test_more_withdraw(self):
        account = BankAccount("55", 2300.0)
        with self.assertRaises(ValueError) as context:
            account.withdraw(22000)
        self.assertIn("недостаточно средств", str(context.exception))

    def test_invalidAmount_withdraw(self):
        for amount in [0, -5]:
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.account.withdraw(amount)

    def test_limit_withdraw(self):
        account = BankAccount("4", 98000.0, dailyLimit=50000.0)
        account.withdraw(49999)
        with self.assertRaises(ValueError) as context:
            account.withdraw(2)
        self.assertIn("превышен дневной лимит", str(context.exception))


    def test_transact_history(self):
        self.account.deposit(200)
        self.account.withdraw(400)
        self.account.deposit(600)

        transactions = self.account.getTransactions()
        self.assertEqual(len(transactions), 3)
        self.assertEqual(transactions[0], ("deposit", 200))
        self.assertEqual(transactions[1], ("withdraw", 400))
        self.assertEqual(transactions[2], ("deposit", 600))

    def test_transact_error(self):
        account = BankAccount("11", 25.0)
        with self.assertRaises(ValueError):
            account.withdraw(99)
        self.assertEqual(len(account.getTransactions()), 0)


    def test_balance(self):
        account = BankAccount("5", 25000.0)
        account.deposit(200)
        account.withdraw(400)
        account.deposit(100)
        self.assertEqual(account.getBalance(), 24900.0)


    def test_mock_getBalance(self):
        account = BankAccount("6", 23456.0)
        account.getBalance = MagicMock(return_value=999)
        result = account.getBalance()
        self.assertEqual(result, 999)
        account.getBalance.assert_called_once()

    def test_mock_deposit(self):
        account = BankAccount("7", 56000.0)
        account.deposit = MagicMock()
        account.deposit(500)
        account.deposit.assert_called_once_with(500)
        self.assertEqual(account.getBalance(), 56000.0)



class TestTransfer(unittest.TestCase):
    def test_transfer_success(self):
        sender = BankAccount("8", 25500.0)
        receiver = BankAccount("9", 500.0)

        transfer(sender, receiver, 250)

        self.assertEqual(sender.getBalance(), 25250.0)
        self.assertEqual(receiver.getBalance(), 750.0)

    def test_transfer_error(self):
        sender = BankAccount("10", 500.0)
        receiver = BankAccount("11", 100.0)

        with self.assertRaises(ValueError):
            transfer(sender, receiver, 600)

        self.assertEqual(sender.getBalance(), 500.0)
        self.assertEqual(receiver.getBalance(), 100.0)



if __name__ == '__main__':
    unittest.main()