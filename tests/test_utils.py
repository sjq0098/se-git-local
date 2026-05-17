"""工具函数单元测试"""
import unittest
from src.utils import format_result, validate_input

class TestUtils(unittest.TestCase):
    def test_format_result(self):
        result = format_result("+", 3, 5, 8)
        self.assertEqual(result, "3 + 5 = 8")

    def test_validate_input_valid(self):
        self.assertEqual(validate_input("42"), 42.0)

    def test_validate_input_invalid(self):
        self.assertIsNone(validate_input("abc"))

if __name__ == "__main__":
    unittest.main()
