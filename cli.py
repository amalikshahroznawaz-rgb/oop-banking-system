from src.models import SavingsAccount, CurrentAccount
from src.services import Bank

def main():
    bank = Bank()

    while True:
        print("\n=== Mini Banking System ===")
        print("1. Open Savings Account")
        print("2. Open Current Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Transfer")
        print("6. View Statement")
        print("7. Exit")
        
        choice = input("Enter choice: ")

        try:
            if choice == '1':
                acc_id = input("Enter Account ID: ")
                owner = input("Enter Owner Name: ")
                bank.open_account(SavingsAccount(acc_id, owner))
                print("Success: Savings Account opened!")

            elif choice == '2':
                acc_id = input("Enter Account ID: ")
                owner = input("Enter Owner Name: ")
                limit = float(input("Enter Overdraft Limit (e.g., 5000): "))
                bank.open_account(CurrentAccount(acc_id, owner, limit))
                print("Success: Current Account opened!")

            elif choice == '3':
                acc_id = input("Enter Account ID: ")
                amount = float(input("Enter deposit amount: "))
                acc = bank.get_account(acc_id)
                acc.deposit(amount)
                print(f"Success: Deposited ${amount:.2f}. New Balance: ${acc.get_balance():.2f}")

            elif choice == '4':
                acc_id = input("Enter Account ID: ")
                amount = float(input("Enter withdrawal amount: "))
                acc = bank.get_account(acc_id)
                acc.withdraw(amount)
                print(f"Success: Withdrew ${amount:.2f}. New Balance: ${acc.get_balance():.2f}")

            elif choice == '5':
                from_id = input("Enter Sender Account ID: ")
                to_id = input("Enter Receiver Account ID: ")
                amount = float(input("Enter transfer amount: "))
                bank.transfer(from_id, to_id, amount)
                print(f"Success: Transferred ${amount:.2f} from {from_id} to {to_id}.")

            elif choice == '6':
                acc_id = input("Enter Account ID: ")
                acc = bank.get_account(acc_id)
                print(f"\n--- Statement for {acc.owner} ({acc_id}) ---")
                for txn in acc.statement():
                    print(f"Date: {txn[0]} | Type: {txn[1]} | Amount: ${txn[2]:.2f} | Balance: ${txn[3]:.2f}")
                print("---------------------------------")

            elif choice == '7':
                print("Exiting...")
                break
            else:
                print("Invalid choice.")

        except (ValueError, KeyError) as e:
            print(f"ERROR: {e}")

if __name__ == "__main__":
    main()