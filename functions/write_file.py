import os

def write_file(working_directory, file_path, content):
    # Convert to absolute paths
    working_directory = os.path.abspath(working_directory)
    if os.path.isabs(file_path):
    # file_path is already absolute, use it as-is
        full_file_path = os.path.abspath(file_path) 
    else:
    # file_path is relative, join it with working_directory first, then make absolute
        full_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # Check if file_path is inside the working_directory
    if not file_path.startswith(working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        # Create the directory if it doesn't exist
        dir_name = os.path.dirname(file_path)
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)

        # Write content to the file
        with open(file_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {str(e)}'
