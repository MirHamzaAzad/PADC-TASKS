"""
Chapter 1 - Recipe 2: Object-Oriented Classes, Inheritance & File I/O
Book Reference: Chapter01/classes.py & Chapter01/file.py

Real-World Scenario:
A commercial bank models shared vs. per-account attributes using OOP classes
and inheritance (`BankAccount` -> `SavingsAccount`), and writes/reads a daily
transaction ledger file (`ledger_sample.txt`) safely with context managers.
"""

from pathlib import Path

LEDGER_FILE = Path(__file__).resolve().parent / "ledger_sample.txt"


class BankAccount:
    """Base account demonstrating class-level vs. instance-level attributes."""

    bank_name = "National Commerce Bank"
    base_fee_pkr = 25

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def summary(self):
        return f"{self.owner:<14} | {self.bank_name} | Fee: Rs. {self.base_fee_pkr} | Balance: Rs. {self.balance:,.2f}"


class SavingsAccount(BankAccount):
    """Subclass inheriting BankAccount and adding profit-rate calculation."""

    def __init__(self, owner, balance, annual_rate=0.12):
        super().__init__(owner, balance)
        self.annual_rate = annual_rate

    def project_yearly_profit(self):
        return round(self.balance * self.annual_rate, 2)


def main():
    print("=== 1. Class Attributes vs. Instance Attributes & Inheritance ===")
    acc_ali = BankAccount("Ali Raza", 50_000)
    acc_sara = SavingsAccount("Sara Khan", 120_000, annual_rate=0.14)

    print("Initial:", acc_ali.summary())
    print("Initial:", acc_sara.summary())

    # Updating class attribute affects all instances that haven't overridden it
    BankAccount.base_fee_pkr = 40
    # Overriding on one instance shadows only that instance
    acc_ali.base_fee_pkr = 10

    print("\nAfter fee policy update (Bank=40, Ali VIP override=10):")
    print("  ", acc_ali.summary())
    print("  ", acc_sara.summary())
    print(f"   Sara's Projected Annual Savings Profit: Rs. {acc_sara.project_yearly_profit():,.2f}")

    print("\n=== 2. File I/O: Writing & Reading Transaction Ledger ===")
    entries = [
        f"TXN-101 | {acc_ali.owner} | DEPOSIT | +Rs. 15,000 -> Balance Rs. {acc_ali.deposit(15_000):,.2f}\n",
        f"TXN-102 | {acc_sara.owner} | DEPOSIT | +Rs. 25,000 -> Balance Rs. {acc_sara.deposit(25_000):,.2f}\n",
    ]

    with open(LEDGER_FILE, "w", encoding="utf-8") as f:
        f.writelines(entries)

    with open(LEDGER_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    print(f"Read back from '{LEDGER_FILE.name}':")
    print(content.strip())

    # Clean up generated sample file to keep workspace tidy
    LEDGER_FILE.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
