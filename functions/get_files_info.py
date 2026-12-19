import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    
    working_directory_abs = os.path.abspath(working_directory)
    target_directory = os.path.normpath(os.path.join(working_directory_abs, directory))
    
    valid_target_directory = os.path.commonpath([working_directory_abs, target_directory]) == working_directory_abs
    
    
    
    if not os.path.isdir(target_directory):
        return f'Error: "{directory}" is not a directory'
        
    if not valid_target_directory:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    else:
        return f'Success: "{directory}" is within the working directory'
        
