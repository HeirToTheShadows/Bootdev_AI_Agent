# tests.py

import unittest
from pkg.calculator import Calculator


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_addition(self):
        result = self.calculator.evaluate("3 + 5")
        self.assertEqual(result, 8)

    def test_subtraction(self):
        result = self.calculator.evaluate("10 - 4")
        self.assertEqual(result, 6)

    def test_multiplication(self):
        result = self.calculator.evaluate("3 * 4")
        self.assertEqual(result, 12)

    def test_division(self):
        result = self.calculator.evaluate("10 / 2")
        self.assertEqual(result, 5)

    def test_nested_expression(self):
        result = self.calculator.evaluate("3 * 4 + 5")
        self.assertEqual(result, 17)

    def test_complex_expression(self):
        result = self.calculator.evaluate("2 * 3 - 8 / 2 + 5")
        self.assertEqual(result, 7)

    def test_empty_expression(self):
        result = self.calculator.evaluate("")
        self.assertIsNone(result)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            self.calculator.evaluate("$ 3 5")

    def test_not_enough_operands(self):
        with self.assertRaises(ValueError):
            self.calculator.evaluate("+ 3")


if __name__ == "__main__":
    unittest.main()

    # tests.py
from functions.get_file_content import get_file_content

def test_get_file_content():
    # Test truncated lorem
    content = get_file_content("calculator", "lorem.txt")
    assert len(content) <= 10050  # accounting for truncation message
    assert '[...File "lorem.txt" truncated at' in content

    # Valid small files
    assert "def" in get_file_content("calculator", "main.py")
    assert "def" in get_file_content("calculator", "pkg/calculator.py")

    # File outside directory
    result = get_file_content("calculator", "/bin/cat")
    assert result.startswith("Error: Cannot read")

    # Non-existent file
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    assert result.startswith("Error: File not found or is not a regular file")


# tests.py
from functions.get_file_content import get_file_content

def test_get_file_content():
    # Test truncated lorem
    content = get_file_content("calculator", "lorem.txt")
    assert len(content) <= 10050  # accounting for truncation message
    assert '[...File "lorem.txt" truncated at' in content

    # Valid small files
    assert "def" in get_file_content("calculator", "main.py")
    assert "def" in get_file_content("calculator", "pkg/calculator.py")

    # File outside directory
    result = get_file_content("calculator", "/bin/cat")
    assert result.startswith("Error: Cannot read")

    # Non-existent file
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    assert result.startswith("Error: File not found or is not a regular file")
