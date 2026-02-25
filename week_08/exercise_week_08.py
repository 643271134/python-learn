"""exercise_week_08.py

主题：网络入门（使用 urllib.parse）
说明：示例只进行本地解析，不会发起网络请求。
"""
from typing import Dict
from urllib.parse import urlparse, parse_qs


def parse_query(url: str) -> Dict[str, str]:
    """解析 URL 并返回查询参数的简化字典（每个参数只取第一个值）。"""
    parsed = urlparse(url)
    qs = parse_qs(parsed.query)
    return {k: v[0] for k, v in qs.items()}


def run_demo() -> None:
    url = "https://example.com/search?q=python&lang=zh&page=2"
    print("解析 URL:", url)
    print("查询参数:", parse_query(url))


if __name__ == "__main__":
    run_demo()

