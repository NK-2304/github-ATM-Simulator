# FILE: atm_service.py

import json
from account import Account
from exceptions import (
    InvalidPinError, AccountNotFoundError, InsufficientFundsError, InvalidAmountError
)

# This is the name of our "database" file
ACCOUNTS_FILE = 'accounts.json' 

class ATMService:
    def __init__(self):
        """Initializes the ATM service by loading accounts from the file."""
        self._accounts = self._load_accounts()

    def _load_accounts(self) -> dict[str, Account]:
        """Loads account data from the JSON file and converts it into Account objects."""
        try:
            with open(ACCOUNTS_FILE, 'r') as f:
                accounts_data = json.load(f)
            
            # Convert the raw dictionary data back into Account objects
            accounts = {}
            for acc_id, data in accounts_data.items():
                accounts[acc_id] = Account(
                    account_id=data['account_id'],
                    pin=data['pin'],
                    balance=data['balance']
                )
            print("[Service]: Accounts loaded from file.")
            return accounts
        except FileNotFoundError:
            print("[Service]: No accounts file found. Starting with empty data.")
            return {} # Start fresh if no file exists
        except json.JSONDecodeError:
            print("[Service]: Error reading accounts file. Starting fresh.")
            return {}

    def _save_accounts(self):
        """Saves the current state of all Account objects back to the JSON file."""
        # We must convert our Account *objects* into a basic dict
        # that JSON can understand. account_obj.__dict__ does this.
        data_to_save = {}
        for acc_id, account_obj in self._accounts.items():
            data_to_save[acc_id] = account_obj.__dict__
            
        with open(ACCOUNTS_FILE, 'w') as f:
            json.dump(data_to_save, f, indent=4)
        print("[Service]: Accounts saved to file.")

    def authenticate(self, account_id: str, pin: str) -> Account:
        """
        Authenticates a user.
        Raises:
            AccountNotFoundError if ID doesn't exist.
            InvalidPinError if PIN is incorrect.
        Returns:
            The authenticated Account object if successful.
        """
        if account_id not in self._accounts:
            raise AccountNotFoundError(f"Account ID '{account_id}' not found.")
            
        account = self._accounts[account_id]
        
        if account.pin != pin:
            raise InvalidPinError("The PIN provided is incorrect.")
            
        # If we get here, authentication is successful
        return account

    def check_balance(self, account: Account) -> float:
        """Returns the balance for an authenticated account."""
        return account.balance

    def deposit(self, account: Account, amount: float):
        """Deposits a positive amount into the account."""
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive.")
            
        account.balance += amount
        self._save_accounts() # Save the change
        print(f"[Service]: Deposited ₹{amount}. New balance: ₹{account.balance}")

    def withdraw(self, account: Account, amount: float):
        """Withdraws a positive amount from the account."""
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive.")
            
        if amount > account.balance:
            raise InsufficientFundsError("Cannot withdraw more than the available balance.")
            
        account.balance -= amount
        self._save_accounts() # Save the change
        print(f"[Service]: Withdrew ₹{amount}. New balance: ₹{account.balance}")

    def create_account(self, account_id: str, pin: str, initial_balance: float = 0.0):
        """(Helper) Creates a new account. Used to add test data."""
        if account_id in self._accounts:
            raise Exception(f"Account ID '{account_id}' already exists.")
        if initial_balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative.")
            
        new_account = Account(account_id, pin, initial_balance)
        self._accounts[account_id] = new_account
        self._save_accounts()
        print(f"[Service]: New account created: {account_id}")
        return new_account
