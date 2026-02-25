"""exercise_week_05.py

主题：面向对象基础
示例：实现简单的 BankAccount 类并演示基本操作。
"""
from typing import List


class InsufficientFunds(Exception):
    pass


class BankAccount:
    """简单的银行账户类。"""
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self.balance = float(balance)
        self._history: List[str] = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("存款金额必须大于 0")
        self.balance += amount
        self._history.append(f"deposit {amount}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("取款金额必须大于 0")
        if amount > self.balance:
            raise InsufficientFunds("余额不足")
        self.balance -= amount
        self._history.append(f"withdraw {amount}")

    def transfer_to(self, other: "BankAccount", amount: float) -> None:
        if not isinstance(other, BankAccount):
            raise TypeError("目标必须是 BankAccount")
        self.withdraw(amount)
        other.deposit(amount)
        self._history.append(f"transfer {amount} to {other.owner}")

    def __str__(self) -> str:
        return f"BankAccount(owner={self.owner}, balance={self.balance:.2f})"

    def get_history(self) -> List[str]:
        return list(self._history)


def run_demo() -> None:
    a = BankAccount("Alice", 100.0)
    b = BankAccount("Bob", 50.0)
    a.deposit(25)
    try:
        a.transfer_to(b, 200)
    except InsufficientFunds as e:
        print("转账失败：", e)
    a.transfer_to(b, 50)
    print(a)
    print(b)
    print("交易历史:", a.get_history())


if __name__ == "__main__":
    run_demo()

