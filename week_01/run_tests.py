"""简单的断言测试脚本，用于验证 week_01 的练习函数。"""
from temp_converter import c_to_f, f_to_c
from bmi import calculate_bmi


def test_temp_converter():
    # 摄氏 -> 华氏
    assert abs(c_to_f(0) - 32.0) < 1e-6
    assert abs(c_to_f(100) - 212.0) < 1e-6
    # 华氏 -> 摄氏
    assert abs(f_to_c(32) - 0.0) < 1e-6
    assert abs(f_to_c(212) - 100.0) < 1e-6


def test_bmi():
    bmi_val, cat = calculate_bmi(70, 1.75)
    assert abs(bmi_val - 22.86) < 0.02
    assert cat == "正常"

    # 边界条件
    bmi_val2, cat2 = calculate_bmi(50, 1.80)
    assert cat2 == "偏瘦"


if __name__ == "__main__":
    test_temp_converter()
    test_bmi()
    print("所有测试通过")

