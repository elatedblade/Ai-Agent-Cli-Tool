import os
from config import MAX_CHARS


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of a file, truncated at a maximum number of characters.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory."
                }
            },
            "required": ['file_path']
        }
    }
}

def get_file_content(working_directory: str, file_path: str) -> str:
    
    abs_working_dir = os.path.abspath(working_directory)
    
    target_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
    
    valid_path = os.path.commonpath([abs_working_dir, target_file_path]) == abs_working_dir
    
    if not valid_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    
    try:
        with open(target_file_path) as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
    
    except Exception as e:
        return f"Error: {e}"
    
    