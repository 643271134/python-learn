"""bmi.py

提供 calculate_bmi 函数，计算 BMI 并返回分类。
兼容 Python 3.8+
"""
from typing import Tuple


def calculate_bmi(weight_kg: float, height_m: float) -> Tuple[float, str]:
    """计算身体质量指数（BMI）并返回分类。

    参数:
        weight_kg: 体重（千克）
        height_m: 身高（米）

    返回:
        (bmi, category)
        - bmi: 计算得到的 BMI（四舍五入到 2 位小数）
        - category: 字符串分类：'偏瘦'、'正常'、'超重'、'肥胖'

    分类阈值（简化版，参考 WHO）：
        BMI < 18.5 -> 偏瘦
        18.5 <= BMI < 24.0 -> 正常
        24.0 <= BMI < 28.0 -> 超重
        BMI >= 28.0 -> 肥胖
    """
    if height_m <= 0:
        raise ValueError("height_m 必须大于 0")
    bmi = weight_kg / (height_m * height_m)
    bmi_rounded = round(bmi, 2)

    if bmi < 18.5:
        category = "偏瘦"
    elif bmi < 24.0:
        category = "正常"
    elif bmi < 28.0:
        category = "超重"
    else:
        category = "肥胖"

    return bmi_rounded, category


if __name__ == "__main__":
    # 示例：70kg, 1.75m
    bmi_value, bmi_cat = calculate_bmi(70, 1.75)
    print(f"BMI={bmi_value}, 分类={bmi_cat}")

