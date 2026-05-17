"""项目主入口 - v1.1"""
from calculator import Calculator

def main():
    calc = Calculator()
    print("简易计算器 v1.1")
    print(f"3 + 5 = {calc.add(3, 5)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")
    print(f"2 ^ 8 = {calc.power(2, 8)}")

if __name__ == "__main__":
    main()
