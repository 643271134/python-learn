"""exercise_week_07.py

主题：并发（threading）示例与简单测试样例
"""
from threading import Thread
from typing import List


def worker(n: int, results: List[int], index: int) -> None:
    """简单工作函数：计算 n 的平方并存入 results。"""
    results[index] = n * n


def run_threads(nums: List[int]) -> List[int]:
    results = [0] * len(nums)
    threads: List[Thread] = []
    for i, val in enumerate(nums):
        t = Thread(target=worker, args=(val, results, i))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    return results


def run_demo() -> None:
    nums = [1, 2, 3, 4, 5]
    print("输入:", nums)
    print("并发计算平方:", run_threads(nums))


if __name__ == "__main__":
    run_demo()

