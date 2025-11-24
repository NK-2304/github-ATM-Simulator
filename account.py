class Account:
    def __init__(self, account_id: str, pin: int, balance: float = 0.00):
        self.account_id = account_id
        self.pin = pin
        self.balance = balance

    def __str__(self):
        return f"Account(ID: {self.account_id}, Balance: ₹{self.balance:.2f})"
    