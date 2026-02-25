"""exercise_week_06.py

主题：常用标准库
示例：使用 datetime 和 json 将简单数据保存为带时间戳的 JSON。
"""
import json
from datetime import datetime
from typing import Dict, Any


def make_record(name: str, info: Dict[str, Any]) -> Dict[str, Any]:
    """把 info 包装成带时间戳的记录并返回字典。"""
    return {
        "name": name,
        "info": info,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }


def save_record_as_json(record: Dict[str, Any], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)


def run_demo() -> None:
    rec = make_record("sample", {"value": 123, "valid": True})
    path = "week_06_record.json"
    save_record_as_json(rec, path)
    print("已保存记录到:", path)


if __name__ == "__main__":
    run_demo()

