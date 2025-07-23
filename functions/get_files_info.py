import os


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        files_info = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"

# functions/get_file_content.py
import os
from config import MAX_FILE_CHARACTERS

def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Check if file_path is outside the working_directory
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if path is a regular file
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read file contents
        with open(abs_file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        if len(content) > MAX_FILE_CHARACTERS:
            truncated = content[:MAX_FILE_CHARACTERS]
            truncated += f'\n[...File "{file_path}" truncated at {MAX_FILE_CHARACTERS} characters]'
            return truncated

        return content

    except Exception as e:
        return f'Error: {str(e)}'
    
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

