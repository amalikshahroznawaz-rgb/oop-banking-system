# Mini Banking System

A Mini Banking Backend System implementing core OOP concepts.

## OOP Concepts Used
* **Encapsulation**: Account balance (`_balance`) is strictly private and updated only via methods.
* **Inheritance**: `SavingsAccount` and `CurrentAccount` inherit from `Account`.
* **Polymorphism**: The `withdraw()` method overrides the base logic to allow overdrafts for Current accounts but not Savings.

## Running the CLI
python cli.py

## Running the Tests
python -m unittest tests/test_banking.py