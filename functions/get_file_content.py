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
