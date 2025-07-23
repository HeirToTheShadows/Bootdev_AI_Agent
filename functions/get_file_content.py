import os

MAX_CHARS = 10000
TRUNCATION_NOTICE = "\n[truncated at 10000 characters]"

def get_file_content(root_dir, file_path):
    try:
        # Normalize and secure the path
        full_path = os.path.abspath(os.path.join(root_dir, file_path))
        root_path = os.path.abspath(root_dir)

        # Prevent access outside the root directory
        if not full_path.startswith(root_path):
            return "Error: Access outside root directory is not allowed."

        # Read and possibly truncate file
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()

        if len(content) > MAX_CHARS:
            return content[:MAX_CHARS] + TRUNCATION_NOTICE
        else:
            return content

    except FileNotFoundError:
        return f"Error: File '{file_path}' not found."
    except Exception as e:
        return f"Error: {str(e)}"
