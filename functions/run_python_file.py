import os, sys, subprocess


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes (runs) a Python file and returns its stdout and stderr. Use this when the user asks to run or execute a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the .py file to run, relative to the working directory."
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional command-line arguments to pass to the script."
                }
            },
            "required": ['file_path']
        }
    }
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    
    abs_working_dir = os.path.abspath(working_directory)
    
    target_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
    
    valid_path = os.path.commonpath([abs_working_dir, target_file_path]) == abs_working_dir
    
    if not valid_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if not target_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    command = [sys.executable, target_file_path, *(args or [])]
    
    try:
        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=abs_working_dir
        )
    except subprocess.TimeoutExpired:
        return f"Error: '{file_path}' timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    output = []
    if process.returncode != 0:
        output.append(f"Process exited with code {process.returncode}")
    
    if not process.stdout and not process.stderr:
        output.append("No output produced")
        
    else:
        output.append(f"STDOUT: {process.stdout}")
        output.append(f"STDERR: {process.stderr}")
        
    return "\n".join(output)
    
