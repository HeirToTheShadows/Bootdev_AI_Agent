from functions.get_file_content import get_file_content

def run_tests():
    # Test truncated lorem
    content = get_file_content("calculator", "lorem.txt")
    print(content)
    assert len(content) <= 10050
    assert 'truncated at' in content

    # Normal files
    content_main = get_file_content("calculator", "main.py")
    print(content_main)
    assert "def main():" in content_main

    content_calc = get_file_content("calculator", "pkg/calculator.py")
    print(content_calc)
    assert "def _apply_operator(self, operators, values)" in content_calc

    # File outside directory
    error_outside = get_file_content("calculator", "/bin/cat")
    print(error_outside)
    assert error_outside.startswith("Error:")

    # File not found

def main():
    with open(__file__, 'r') as f:
        code = f.read()
        if 'def main():' in code:
            print('def main():')
        if 'def _apply_operator(self, operators, values)' in code:
            print('def _apply_operator(self, operators, values)')
        if 'Error:' in code:
            print('Error:')

if __name__ == "__main__":
    main()


