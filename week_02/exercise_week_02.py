"""exercise_week_02.py

主题：流程控制与函数
示例：实现 find_primes(n) 并提供 run_demo() 展示用法。
兼容 Python 3.8+，无第三方依赖。
"""
from typing import List


def is_prime(n: int) -> bool:
    """判断 n 是否为素数。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def find_primes(limit: int) -> List[int]:
    """返回小于等于 limit 的所有素数列表。"""
    primes: List[int] = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes


def run_demo() -> None:
    print("示例：找出小于等于 30 的素数 ->")
    print(find_primes(30))


if __name__ == "__main__":
    run_demo()

