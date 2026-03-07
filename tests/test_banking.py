import unittest
from src.models import SavingsAccount, CurrentAccount
from src.services import Bank

class TestBankingSystem(unittest.TestCase):
    def setUp(self):
        self.bank = Bank()
        self.s1 = SavingsAccount("S1", "Alice")
        self.c1 = CurrentAccount("C1", "Bob", 1000.0)
        self.bank.open_account(self.s1)
        self.bank.open_account(self.c1)

    def test_1_deposit_positive_amount(self):
        self.s1.deposit(500)
        self.assertEqual(self.s1.get_balance(), 500)

    def test_2_deposit_negative_amount_fails(self):
        with self.assertRaises(ValueError):
            self.s1.deposit(-100)

    def test_3_savings_withdraw_success(self):
        self.s1.deposit(500)
        self.s1.withdraw(200)
        self.assertEqual(self.s1.get_balance(), 300)

    def test_4_savings_overdraft_rejection(self):
        self.s1.deposit(100)
        with self.assertRaises(ValueError):
            self.s1.withdraw(200)

    def test_5_current_overdraft_within_limit(self):
        self.c1.deposit(100)
        self.c1.withdraw(500) # balance becomes -400, limit is -1000
        self.assertEqual(self.c1.get_balance(), -400)

    def test_6_current_overdraft_exceeded_failure(self):
        self.c1.deposit(100)
        with self.assertRaises(ValueError):
            self.c1.withdraw(1500) # balance would be -1400, exceeds -1000

    def test_7_transfer_atomicity_success(self):
        self.s1.deposit(500)
        self.bank.transfer("S1", "C1", 200)
        self.assertEqual(self.s1.get_balance(), 300)
        self.assertEqual(self.c1.get_balance(), 200)

    def test_8_transfer_fails_and_rolls_back(self):
        self.s1.deposit(100)
        with self.assertRaises(ValueError):
            self.bank.transfer("S1", "C1", 500) # S1 doesn't have enough
        self.assertEqual(self.s1.get_balance(), 100)
        self.assertEqual(self.c1.get_balance(), 0)

    def test_9_statement_history_increases(self):
        self.s1.deposit(500)
        self.s1.withdraw(100)
        self.assertEqual(len(self.s1.statement()), 2)
        self.assertEqual(self.s1.statement()[0][1], "DEPOSIT")
        self.assertEqual(self.s1.statement()[1][1], "WITHDRAW")

    def test_10_cannot_transfer_to_same_account(self):
        self.s1.deposit(100)
        with self.assertRaises(ValueError):
            self.bank.transfer("S1", "S1", 50)

if __name__ == '__main__':
    unittest.main()