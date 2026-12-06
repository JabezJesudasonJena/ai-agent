import os

def write_file(working_directory: str, file_path: str, content: str) -> str:

    # Input validation: Ensure that the file_path is within the working_directory
    working_directory = os.path.abspath(working_directory)
    file_path = os.path.abspath(
        os.path.join(working_directory, file_path)
    )

    if os.path.commonpath([working_directory, file_path]) != working_directory:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # Check if the file_path is a director:
    if os.path.isdir(file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    

    # Open the file in write mode and write the content
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Unable to write to file "{file_path}". Exception: {str(e)}'


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specified file relative to the working directory, creating or overwriting the file as needed",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write into the file",
                },
            },
            "required": ["file_path", "content"],
        },
    }
}
