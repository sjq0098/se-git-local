"""工具函数"""
def format_result(operation, a, b, result):
    return f"{a} {operation} {b} = {result}"

def validate_input(value):
    try:
        return float(value)
    except ValueError:
        return None
