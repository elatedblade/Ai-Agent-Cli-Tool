import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    
    abs_working_dir = os.path.abspath(working_directory)
    target_directory = os.path.normpath(os.path.join(abs_working_dir, directory))
    
    valid_target_directory = os.path.commonpath([abs_working_dir, target_directory]) == abs_working_dir
    
    
    
    if not os.path.isdir(target_directory):
        return f'Error: "{directory}" is not a directory'
        
    if not valid_target_directory:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    

    try:
        lines = []
        for name in os.listdir(target_directory):
            path = os.path.join(target_directory, name)
            lines.append(f'- {name}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}')
        return '\n'.join(lines)
    except Exception as e:
        return f'Error: {e}'
    
    