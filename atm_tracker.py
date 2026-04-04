"""
ATM Balance Tracker (intentionally buggy for debugging practice)

This script demonstrates a logic error:
- The code runs without crashing.
- But the math is wrong because deposit input stays as a string.
"""

print("=== ATM Balance Tracker ===")

# We keep the current balance as text on purpose so the bug can happen.
current_balance = "100"

print(f"Current balance: ${current_balance}")
deposit_amount = input("Enter deposit amount: $")

# LOGIC BUG:
# This is string concatenation, not numeric addition.
# Example: "100" + "50" -> "10050"
current_balance = current_balance + deposit_amount

print(f"Updated balance: ${current_balance}")
