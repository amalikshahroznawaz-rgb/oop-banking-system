from __future__ import annotations
from datetime import date
from typing import List, Tuple

# (iso_date, type, amount, balance_after)
Txn = Tuple[str, str, float, float] 

class Account:
    def __init__(self, account_id: str, owner: str):
        self.account_id = account_id
        self.owner = owner
        self._balance: float = 0.0
        self._history: List[Txn] = []

    def _record(self, typ: str, amount: float) -> None:
        self._history.append((date.today().isoformat(), typ, amount, self._balance))

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be strictly positive.")
        self._balance += amount
        self._record("DEPOSIT", amount)

    def get_balance(self) -> float:
        return self._balance

    def set_balance(self, new_balance: float) -> None:
        self._balance = new_balance

    def withdraw(self, amount: float) -> None:
        # To be overridden by subclasses
        raise NotImplementedError

    def transfer(self, to: "Account", amount: float) -> None:
        if self.account_id == to.account_id:
            raise ValueError("Cannot transfer to the same account.")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        
        # Atomic transfer: withdraw first. If it fails, deposit never happens.
        self.withdraw(amount)
        try:
            to.deposit(amount)
        except Exception as e:
            # Rollback if deposit fails for some unexpected reason
            self._balance += amount
            self._history.pop()
            raise e

    def statement(self) -> List[Txn]:
        return list(self._history)

class SavingsAccount(Account):
    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self._balance - amount < 0:
            raise ValueError("Insufficient funds. Savings account cannot go below $0.")
        self._balance -= amount
        self._record("WITHDRAW", amount)

class CurrentAccount(Account):
    def __init__(self, account_id: str, owner: str, overdraft_limit: float = 5000.0):
        super().__init__(account_id, owner)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self._balance - amount < -self.overdraft_limit:
            raise ValueError(f"Overdraft limit of ${self.overdraft_limit} exceeded.")
        self._balance -= amount
        self._record("WITHDRAW", amount)