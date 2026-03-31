#!/usr/bin/env python3
import datetime
import json
import sys


def build_item(title: str, subtitle: str, valid: bool, arg: str = "") -> str:
    return json.dumps(
        {
            "items": [
                {
                    "title": title,
                    "subtitle": subtitle,
                    "valid": valid,
                    "arg": arg,
                }
            ]
        },
        ensure_ascii=False,
    )


def parse_timestamp(raw: str) -> float:
    value = raw.strip()
    if not value:
        raise ValueError("请输入时间戳")

    num = float(value)

    # 10位左右视为秒，13位左右视为毫秒
    if abs(num) >= 1e12:
        return num / 1000
    return num


def format_time(ts_seconds: float) -> str:
    dt = datetime.datetime.fromtimestamp(ts_seconds)
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def main() -> None:
    query = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        ts_seconds = parse_timestamp(query)
        formatted = format_time(ts_seconds)
        print(build_item(formatted, "按回车复制结果", True, formatted))
    except Exception as exc:  # noqa: BLE001
        print(build_item("时间戳格式错误", str(exc), False, ""))


if __name__ == "__main__":
    main()
