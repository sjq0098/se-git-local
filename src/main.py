"""项目主入口"""
from calculator import Calculator

def main():
    calc = Calculator()
    print("简易计算器 v1.0")
    print(f"3 + 5 = {calc.add(3, 5)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")

if __name__ == "__main__":
    main()
