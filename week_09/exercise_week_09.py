"""exercise_week_09.py

主题：第三方库与环境管理（示例脚本用于生成示例 requirements.txt）
说明：脚本不会进行包安装，只会生成 requirements.txt 模拟内容。
"""
from typing import List


def generate_requirements(packages: List[str], path: str = "requirements.txt") -> None:
    """将 packages 列表写入 requirements.txt（每项单独一行）。"""
    with open(path, "w", encoding="utf-8") as f:
        for p in packages:
            f.write(p + "\n")


def run_demo() -> None:
    sample = ["requests==2.31.0", "numpy==1.26.0"]
    path = "requirements_example.txt"
    generate_requirements(sample, path)
    print("已生成示例 requirements:", path)


if __name__ == "__main__":
    run_demo()

