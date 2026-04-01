import os
from google.genai import types


schema_write_files = types.FunctionDeclaration(
    name="write_files",
    description="writes content to a file in a directory relative to the working directory, if the path doesnt exixts it creates the necessary directories",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to the file to write on, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content to write on the file",
            ),
        },
        required = ["file_path","content"]        
    ),
)



def write_files(working_directory, file_path, content):
    try:
        abs_proyect_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_proyect_path, file_path))
        is_valid_dir = os.path.commonpath([abs_proyect_path, target_dir]) == abs_proyect_path

        if not is_valid_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_dir), exist_ok = True)
        with open(target_dir, mode = "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

        

    except Exception as e:
        return f'Error: {e}'