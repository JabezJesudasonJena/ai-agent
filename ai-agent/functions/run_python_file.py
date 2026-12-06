import os
import subprocess as sb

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

    command = ["python", abs_file_path]

    if args:
        command.extend(args)

    # set a timeout of 30 seconds for the subprocess to complete
    try:
        output = sb.run(command, cwd=abs_working_directory, check=True, capture_output=True, text=True, timeout=30)
        if not output.stdout or output.stdout.strip() == "" :
            return "No output produced"
        return f'STDOUT: {output.stdout}\n STDERR: {output.stderr}'
    except Exception as e:
        return f"STDERR: executing Python file: {output.stderr}"

