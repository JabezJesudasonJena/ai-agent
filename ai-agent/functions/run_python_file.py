import os
import subprocess as sb
import sys

def run_python_file(
        working_directory: str, file_path: str, args: list[str] | None = None
    ) -> str:

    # Input validation: Ensure that the file_path is within the working_directory
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(
        os.path.join(abs_working_directory, file_path)
    )

    if os.path.commonpath([abs_working_directory, abs_file_path]) != abs_working_directory:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if abs_file_path.endswith('.py') is False:
        return f'Error: "{file_path}" is not a Python file'

    # add an handler to check that if that file exists or not
    if not os.path.exists(abs_file_path):
        return f'Error: "{file_path}" does not exist'

    # command = ["python", abs_file_path]
    command = [sys.executable, abs_file_path]

    if args:
        command.extend(args)

    # set a timeout of 30 seconds for the subprocess to complete
    try:
        output = sb.run(
            command,
            cwd=abs_working_directory,
            capture_output=True,
            text=True,
            timeout=30,
        )
        if not output.stdout.strip() and not output.stderr.strip():
            return "No output produced"

        parts = []
        if output.stdout:
            parts.append(f"STDOUT:\n{output.stdout}")
        if output.stderr:
            parts.append(f"STDERR:\n{output.stderr}")
        if output.returncode != 0:
            parts.append(f"Process exited with code {output.returncode}")
        return "\n".join(parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within a given working directory, optionally with command-line arguments, and returns the output or error messages",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": ["array", "null"],
                    "items": {"type": "string"},
                    "description": "(Optional) List of command-line arguments to pass to the Python file during execution",
                },
            },
            "required": ["file_path"],
        },
    }
}