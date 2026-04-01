import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="tries to run a python file in the path provided, relative to the working directory. It returns an error if it's not a python file or doesn't exist",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to the file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items = types.Schema(
                    type=types.Type.STRING,
                ),
                description="args to pass to the file, default is None, may pass as many arguments as needed",
            ),
        },
        required=["file_path"],
    ),
)



def run_python_file(working_directory, file_path, args=None):
    try:
        abs_proyect_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_proyect_path, file_path))
        is_valid_dir = os.path.commonpath([abs_proyect_path, target_dir]) == abs_proyect_path

        if not is_valid_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]

        if args:
            command.extend(args)

        processed = subprocess.run(command, cwd=os.path.dirname(target_dir), capture_output=True, text=True,timeout=30)

        output = ""
        if processed.returncode != 0:
            output += f"Process exited with the code {processed.returncode}"

        if not processed.stdout and not processed.stderr:
            output += "No output produced"

        else:
            output += f"STDOUT:\n{processed.stdout}\nSTDERR:\n{processed.stderr}"

        return output

        
    except Exception as e:
        return f"Error: executing Python file: {e}"