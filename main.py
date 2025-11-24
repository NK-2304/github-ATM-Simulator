# FILE: main.py

from atm_service import ATMService
from exceptions import ATMError, InvalidAmountError
import sys

def run_authenticated_menu(atm: ATMService, account):
    """Shows the menu after a user is successfully logged in."""
    while True:
        print("\n--- User Menu ---")
        print(f"Welcome, {account.account_id}")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Logout")
        choice = input("Enter choice: ")

        try:
            if choice == '1':
                balance = atm.check_balance(account)
                print(f"\n>> Your current balance is: ₹{balance:.2f}")

            elif choice == '2':
                amount_str = input("Enter amount to deposit: ")
                amount = float(amount_str) # This line can raise ValueError
                atm.deposit(account, amount)
                print(f"\n>> Successfully deposited ₹{amount:.2f}")

            elif choice == '3':
                amount_str = input("Enter amount to withdraw: ")
                amount = float(amount_str) # This line can raise ValueError
                atm.withdraw(account, amount)
                print(f"\n>> Successfully withdrew ₹{amount:.2f}")

            elif choice == '4':
                print("\n>> Logging out...")
                return # This exits the function and goes back to the main login screen
            
            else:
                print("Invalid choice, please try again.")

        # This one 'except' block catches all our *known* ATM errors
        except ATMError as e:
            print(f"\n[Error] {e}") # Prints the friendly error from the exception
        
        # This catches if the user types 'abc' instead of a number
        except ValueError:
            print("\n[Error] Invalid input. Please enter a valid number.")

def main():
    """The main entry point of the application."""
    atm = ATMService() # Initialize the "brain"
    print("\n--- Welcome to the ATM ---")
    
    # This block "seeds" the ATM with two test accounts if the file is empty.
    # We use a try/except to ignore the error if they already exist.
    try:
        atm.create_account("12345", "1234", 10000.0) # 10,000 INR
        atm.create_account("98765", "9876", 5000.0)  # 5,000 INR
    except Exception:
        pass # Accounts likely already exist, which is fine

    # Main application loop (Login Screen)
    while True:
        account_id = input("\nPlease enter your account ID (or 'q' to quit): ")
        if account_id.lower() == 'q':
            print("Thank you for using the ATM. Goodbye.")
            sys.exit() # Quits the entire program

        pin = input("Please enter your PIN: ")

        try:
            # Try to log in by calling the "brain"
            authenticated_account = atm.authenticate(account_id, pin)
            
            # If it succeeds, run the inner menu
            print("\n>> Login successful.")
            run_authenticated_menu(atm, authenticated_account)
            
        except ATMError as e:
            # If authenticate() fails, it raises an error. We catch it here.
            print(f"\n[Login Failed] {e}")
            # The loop continues, asking for ID and PIN again

if __name__ == "__main__":
    main()