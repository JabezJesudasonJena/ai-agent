import json
from collections.abc import Callable

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file



def call_function(tool_call, verbose: bool = False) -> dict:

    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")


    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else: 
        print(f" - Calling function: {function_name}")

    working_directory = "./calculator"

    if tool_call.function.name == "get_files_info":
        res =  get_files_info(working_directory, function_args.get("directory") or ".")
    elif tool_call.function.name == "get_file_content":
        res = get_file_content(working_directory, function_args.get("file_path"))
    elif tool_call.function.name == "run_python_file":
        function_args = json.loads(tool_call.function.arguments or "{}")
        res =  run_python_file(working_directory, function_args.get("file_path"), function_args.get("args"))
    elif tool_call.function.name == "write_file":
        function_args = json.loads(tool_call.function.arguments or "{}")
        res = write_file(working_directory, function_args.get("file_path"), function_args.get("content"))
    else:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }


    function_map: dict[str, Callable[..., str]] = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file
    }


    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": res,
    }










