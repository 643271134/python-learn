"""exercise_week_10.py

主题：项目骨架生成器（MVP 支持脚本）
"""
import os
from typing import List


def create_project_skeleton(base_path: str, name: str, modules: List[str]) -> str:
    """在 base_path 下创建一个项目骨架并返回项目路径。"""
    project_path = os.path.join(base_path, name)
    os.makedirs(project_path, exist_ok=True)
    for m in modules:
        os.makedirs(os.path.join(project_path, m), exist_ok=True)
        # 在每个包目录下创建 __init__.py
        init_path = os.path.join(project_path, m, "__init__.py")
        with open(init_path, "w", encoding="utf-8") as f:
            f.write("# init for module {}\n".format(m))
    # 创建 README
    with open(os.path.join(project_path, "README.md"), "w", encoding="utf-8") as f:
        f.write(f"# {name}\n\n项目骨架由 exercise_week_10.py 自动生成。\n")
    return project_path


def run_demo() -> None:
    path = create_project_skeleton(".", "sample_mvp", ["app", "tests", "docs"])
    print("已生成项目骨架:", path)


if __name__ == "__main__":
    run_demo()

