"""日志模块"""
import datetime

def log_operation(op, a, b, result):
    timestamp = datetime.datetime.now().isoformat()
    return f"[{timestamp}] {op}({a}, {b}) = {result}"
