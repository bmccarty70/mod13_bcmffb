import re
from datetime import datetime

def validate_symbol(symbol: str) -> bool:
    return bool(re.fullmatch(r"[A-Z]{1,7}", symbol))

def validate_chart_type(value: str) -> bool:
    return value in ("1", "2")

def validate_time_series(value: str) -> bool:
    return value in ("1", "2", "3", "4")

def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False