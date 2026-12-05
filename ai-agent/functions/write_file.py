import os

def write_file(working_directory: str, file_path: str, content: str) -> str:

    # Input validation: Ensure that the file_path is within the working_directory
    working_directory = os.path.normpath(working_directory)
    file_path = os.path.normpath(file_path)
    if not file_path.startswith(working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    # Check if the file_path is a director:
    if os.path.isdir(file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    

    