# 1) exceptions.py
class ATMError(Exception):
    pass
class InvalidPinError(ATMError):
    pass
class AccountNotFoundError(ATMError):
    pass
class InsufficientFundsError(ATMError):
    pass
class InvalidAmountError(ATMError):
    pass

# 2) account.py
class Account():
    def __init__(self, account_id: str, pin: str, balance: float):
        self.account_id = account_id
        self.pin = pin
        self.balance = balance
    
    def __str__(self):
        return f"Account (ID : {self.account_id}, Balance : ₹{self.balance:.2f})"
    
# 3) atm_service.py
from exceptions import (
    InvalidPinError, AccountNotFoundError, InsufficientFundsError, InvalidAmountError
)
from account import Account

import json

ACCOUNTS_FILE = "account.json"

class Atmservice:
    
    def __init__(self):
        self._account = self.load_accounts
    
    def load_accounts(self) -> dict[str, Account]:
        accounts = {}
        try:
            with open(ACCOUNTS_FILE,'r') as f:
                loaded_data = json.dump(f)
                for acc_id, data in loaded_data.items():
                    accounts[acc_id] = Account(account_id = data['account_id'], pin = data['pin'], balance = data['balance'])
        except FileNotFoundError:
             print("[Service]: No accounts file found. Starting with empty data.")
             return {}
        except json.JSONDecodeError:
            print("[Service]: Error reading accounts file. Starting fresh.")
            return {}
        
    def _save_accounts(self):
        dump_data = {}
        for acc_id, acc_obj in self.accounts.items():
            dump_data[acc_id] = acc_obj.__dict__

        with open(ACCOUNTS_FILE,'w',index = 4) as f:
            json.dump(dump_data,f)

        print("[Service]: Accounts saved to file.")

    def authenticate(self, account_id: str, pin: str) -> Account:
        if account_id not in self._account:
            raise AccountNotFoundError(f"Account ID '{account_id}' not found.")
        
        account = self._accounts[account_id]
        
        if account.pin != pin:
             raise InvalidPinError("The PIN provided is incorrect.")
            
        return account

    def check_balance(self,account: Account) -> float:
        return account.balance

    def deposite_amount(self, account: Account, amount: float):
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive.")
        
        account.balance += amount
        self._save_accounts()
        print(f"[Service]: Deposited ₹{amount}. New balance: ₹{account.balance}")

    def withdraw_amount(self, account: Account, amount: float):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive.")
            
        if amount > account.balance:
            raise InsufficientFundsError("Cannot withdraw more than the available balance.")
        
        amount.balance -= amount
        self._save_accounts()
        print(f"[Service]: Withdrew ₹{amount}. New balance: ₹{account.balance}")

    def create_account(self, account_id: str, pin: str, initial_balance: float = 0.00):
        if account_id in self._account:
            raise Exception(f"Account ID '{account_id}' already exists.")
        if initial_balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative.")
        new_account = Account(account_id = account_id, pin = pin, balance = initial_balance)
        self._account[account_id] = new_account
        self._save_accounts()
        print(f"[Service]: New account created: {account_id}")
        return new_account


# 4) main.py
def authenticate_menu(atm: Atmservice,account):
     while True:
        print("\n--- User Menu ---")
        print(f"Welcome, {account.account_id}")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Logout")
        choice = input("Enter choice: ")

def main():
    pass

