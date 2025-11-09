import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    if file_path.startswith('..'):
        original_path = file_path
        file_path = os.path.abspath(file_path)
    full_path =  os.path.join(working_directory, file_path)
    root, extension = os.path.splitext(file_path)
    if working_directory not in full_path:
        return f'Error: Cannot execute "{original_path}" as it is outside the permitted working directory'
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    if extension != ".py":
        return f'Error: "{file_path}" is not a Python file.'
    try:
        result = subprocess.run(["python3", full_path, *args], capture_output=True, text=True, timeout=30, check=True)
        if result.stdout:
            return_list = [f'STDOUT: {result.stdout}']
        else:
            return_list = [f'No output produced']
        if result.stderr:
            return_list.append(f'STDERR: {result.stderr}')
        return " ".join(return_list)
    except subprocess.CalledProcessError as exc:
        return f"Error: executing Python file: {exc}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified python file and returns it's output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file you'd like to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="List of arguments to pass into the python file",
            ),
        },
    ),
)



    