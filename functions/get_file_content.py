import os
from . import config
from google import genai
from google.genai import types

def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    absolute_path = os.path.abspath(full_path)
    if working_directory not in full_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    with open(full_path, "r") as f:
        file_content_string = f.read(config.MAX_LENGTH)
        if len(file_content_string) >= config.MAX_LENGTH:
            return f'{file_content_string} [...File "{file_path}" truncated at 10000 characters]'
        else:
            return file_content_string 

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Outputs the content of files at the specified file path, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file you'd like to review, relative to the working directory.",
            ),
        },
    ),
)