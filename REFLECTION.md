# Project Reflection & SOLID Principles

## 1. SOLID Principles Applied
This project was a great exercise in the **Liskov Substitution Principle (LSP)**. The `Bank` class expects base `Account` objects. Because `SavingsAccount` and `CurrentAccount` strictly follow the contract of the base `Account` class (even though they override `withdraw()`), the system works flawlessly without needing to know which specific account type it is dealing with.

## 2. Which OOP Concept was the Hardest?
**Inheritance and Polymorphism** were the main challenges. Writing the base `withdraw` method and then correctly overriding it in the subclasses so that `CurrentAccount` allowed overdrafts while `SavingsAccount` strictly blocked them required careful testing.

## 3. What Design Mistakes Did I Make Initially?
Initially, I didn't make the transfer process atomic. If a withdrawal succeeded but the deposit failed, the money just disappeared. I had to redesign the `transfer` method to catch exceptions and roll back the withdrawal so no money was lost.

## 4. What Would I Improve?
I would add a proper logging mechanism using Python's `logging` library instead of just printing the statements to the console. This would create a permanent, auditable ledger of all transactions.