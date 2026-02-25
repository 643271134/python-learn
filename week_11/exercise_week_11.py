"""exercise_week_11.py

主题：项目实现与测试（内置断言示例）
"""
from typing import List


def sum_list(nums: List[int]) -> int:
    return sum(nums)


def test_sum_list() -> None:
    assert sum_list([1, 2, 3]) == 6
    assert sum_list([]) == 0
    assert sum_list([-1, 1]) == 0


def run_demo() -> None:
    print("正在运行内置测试...")
    test_sum_list()
    print("测试通过")


if __name__ == "__main__":
    run_demo()

