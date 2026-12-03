import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    # Get abs pat eg: calc -> C:\f\cs\proj\ai-agent\calculator
    working_dir_abs = os.path.abspath(working_directory)

    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    try:
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        # add an if statement to if the target_dir is a directory
        if not os.path.isdir(target_dir):
            print(f'Error: "{directory}" is not a directory')
        print(f'Success: "{directory}" is within the working directory')
    except Exception as e:
        return f"Error: {str(e)}"


