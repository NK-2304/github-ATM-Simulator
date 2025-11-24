class ATMError(Exception):
    """Base exception for all ATM-related errors."""
    pass

class InvalidPinError(ATMError):
    """Raised when the provided PIN is incorrect."""
    pass

class AccountNotFoundError(ATMError):
    """Raised when an account ID is not found."""
    pass

class InsufficientFundsError(ATMError):
    """Raised when a withdrawal is attempted for more than the available balance."""
    pass

class InvalidAmountError(ATMError):
    """Raised when a deposit or withdrawal amount is zero or negative."""
    pass