import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    if directory.startswith('..'):
        directory = os.path.abspath(directory)
    full_path = os.path.join(working_directory, directory)
    if os.path.isdir(full_path) == False:
        return f'Error: "{directory}" is not a directory'
    elif working_directory not in full_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    else:
        ls = os.listdir(full_path)
        entry_details = []
        for entry in ls:
            dir_check = not os.path.isfile(entry)
            size = os.path.getsize(f"{full_path}/{entry}")
            string = f"- {entry}: file_size={size}, is_dir={dir_check}"
            entry_details.append(string)
        return_string = "\n".join(entry_details)
        return return_string

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)