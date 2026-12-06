import os

def get_file_content(working_directory: str, file_path: str) -> str:
    abs_working_dir = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(abs_working_dir, file_path))

    try:
        if os.path.commonpath([abs_working_dir, abs_directory]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    except ValueError:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_directory):
        return f'Error: File not found or is not a regular file: "{file_path}"'


    max_chars = 10000

    try: 
        with open(abs_directory, 'r', encoding='utf-8') as file:
            content = file.read(max_chars)
            if len(content) >= max_chars:
                content += f'[...File "{file_path}" truncated at {max_chars} characters]'
            return content
    except Exception as e:
        return f'Error: Unable to read file "{file_path}". Exception: {str(e)}'

schema_get_file_content = {
    "type"  : "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the content of a specified file relative to the working directory, returning its content as a string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            },
        },
    }
}
    