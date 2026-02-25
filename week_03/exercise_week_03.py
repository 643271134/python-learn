"""exercise_week_03.py

主题：数据结构
示例：实现 frequency 和 unique_preserve_order
"""
from typing import Any, Dict, List


def frequency(items: List[Any]) -> Dict[Any, int]:
    """统计 items 中每个元素出现的次数，返回字典。

    示例：frequency(["a","b","a"]) -> {"a":2, "b":1}
    """
    freqs: Dict[Any, int] = {}
    for it in items:
        freqs[it] = freqs.get(it, 0) + 1
    return freqs


def unique_preserve_order(items: List[Any]) -> List[Any]:
    """返回去重后且保持原始顺序的元素列表。"""
    seen = set()
    result: List[Any] = []
    for it in items:
        if it not in seen:
            seen.add(it)
            result.append(it)
    return result


def run_demo() -> None:
    sample = ["a", "b", "a", "c", "b"]
    print("frequency:", frequency(sample))
    print("unique_preserve_order:", unique_preserve_order(sample))


if __name__ == "__main__":
    run_demo()

