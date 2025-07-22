import os

def get_files_info(working_directory, directory="."):
    try:
        # Resolve absolute paths
        full_path = os.path.abspath(os.path.join(working_directory, directory))
        working_directory_abs = os.path.abspath(working_directory)

        # Validate that the path is within working_directory
        if not full_path.startswith(working_directory_abs):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Validate that the path is a directory
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        # Build the result string
        entries = []
        for item in os.listdir(full_path):
            item_path = os.path.join(full_path, item)
            try:
                is_dir = os.path.isdir(item_path)
                file_size = os.path.getsize(item_path)
                entries.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
            except Exception as e:
                entries.append(f"- {item}: Error getting info: {e}")

        return "\n".join(entries)

    except Exception as e:
        return f"Error: {e}"


