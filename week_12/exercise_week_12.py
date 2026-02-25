"""exercise_week_12.py

主题：性能测量示例（timeit）
"""
import time
from typing import List


def sum_loop(nums: List[int]) -> int:
    total = 0
    for n in nums:
        total += n
    return total


def sum_builtin(nums: List[int]) -> int:
    return sum(nums)


def measure(func, nums: List[int], repeat: int = 1000) -> float:
    start = time.perf_counter()
    for _ in range(repeat):
        func(nums)
    end = time.perf_counter()
    return (end - start) / repeat


def run_demo() -> None:
    nums = list(range(1000))
    t1 = measure(sum_loop, nums, repeat=200)
    t2 = measure(sum_builtin, nums, repeat=200)
    print(f"每次平均 time_loop: {t1:.8f} s")
    print(f"每次平均 time_builtin: {t2:.8f} s")


if __name__ == "__main__":
    run_demo()

