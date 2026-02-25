"""exercise_week_04.py

主题：文件与异常处理
示例：实现 safe_read_lines 并在 run_demo 中写入并读取临时文件。
"""
from typing import List


def safe_read_lines(file_path: str) -> List[str]:
    """尝试读取文件并返回行列表；文件不存在时抛出 FileNotFoundError。"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        raise


def run_demo() -> None:
    sample_path = "week_04_sample.txt"
    # 先写入一个示例文件
    with open(sample_path, "w", encoding="utf-8") as f:
        f.write("line1\nline2\nline3\n")
    # 然后安全读取
    lines = safe_read_lines(sample_path)
    print("读取到的行:", lines)


if __name__ == "__main__":
    run_demo()

