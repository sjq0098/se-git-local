"""计算器模块 - v1.2 增加取模运算"""
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("除数不能为零")
        return a / b

    def power(self, a, b):
        """幂运算"""
        return a ** b

    def modulo(self, a, b):
        """取模运算"""
        if b == 0:
            raise ValueError("除数不能为零")
        return a % b
