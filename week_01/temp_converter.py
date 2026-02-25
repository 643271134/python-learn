"""temp_converter.py

提供摄氏度和华氏度互转函数。
兼容 Python 3.8+
"""
from typing import Union

Number = Union[int, float]


def c_to_f(celsius: Number) -> float:
    """将摄氏度转换为华氏度。

    公式：F = C * 9/5 + 32

    参数:
        celsius: 摄氏温度（数值）

    返回:
        对应的华氏温度（float）
    """
    return float(celsius) * 9.0 / 5.0 + 32.0


def f_to_c(fahrenheit: Number) -> float:
    """将华氏度转换为摄氏度。

    公式：C = (F - 32) * 5/9

    参数:
        fahrenheit: 华氏温度（数值）

    返回:
        对应的摄氏温度（float）
    """
    return (float(fahrenheit) - 32.0) * 5.0 / 9.0


if __name__ == "__main__":
    # 简单示例
    print("示例：摄氏 0 -> 华氏", c_to_f(0))
    print("示例：华氏 212 -> 摄氏", f_to_c(212))

