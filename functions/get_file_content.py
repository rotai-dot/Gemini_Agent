import os
from config import MAX_CHARS
from google.genai import types


schema_get_file_content = types.FunctionDeclaration( 
    name="get_file_content",
    description="opens a file in a directory relative to the working directory, returns a string truncated at predefined MAX_CHARS, if there is still something to retrieve it returns a message at the end",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file to read from, relative to the working directory",
            ),
        },
        required = ["file_path"]
    ),
)

def get_file_content(working_directory, file_path):
    try:
        abs_proyect_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_proyect_path, file_path))
        is_valid_file = os.path.commonpath([abs_proyect_path, target_file]) == abs_proyect_path

        if not is_valid_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file, "r") as f:
            file_content_str = f.read(MAX_CHARS) 
            if f.read(1):
                file_content_str += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content_str
        
        
        
        

        

    except Exception as e:
        return f'Error: {e}'