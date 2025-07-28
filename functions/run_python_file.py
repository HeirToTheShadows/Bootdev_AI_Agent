import subprocess
import os

def run_python_file(working_directory, file_path, args=[]):
    
    try:
        # Normalize paths
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Check if the file is within the working directory
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if the file exists
        if not os.path.exists(abs_file_path):
            return f'Error: File "{file_path}" not found.'

        # Check if it's a Python file
        if not abs_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'

        # Run the Python file
        completed_process = subprocess.run(
            ['python', abs_file_path] + args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=working_directory,
            timeout=30,
            text=True
        )

        output_parts = []

        if completed_process.stdout:
            output_parts.append(f'STDOUT:\n{completed_process.stdout}')
        if completed_process.stderr:
            output_parts.append(f'STDERR:\n{completed_process.stderr}')
        if completed_process.returncode != 0:
            output_parts.append(f'Process exited with code {completed_process.returncode}')
        if not output_parts:
            return "No output produced."

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"
