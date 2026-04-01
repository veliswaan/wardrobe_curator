from strands.tools import tool
import os

@tool
def read_file(file_path: str) -> str:
    """Reads the contents of a file and returns it as a string."""
    try:
        if not os.path.exists(file_path):
            return "Error: File '" + file_path + "' does not exist"
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return "Contents of " + file_path + ": " + content
    except Exception as e:
        return "Error reading file '" + file_path + "': " + str(e)

@tool
def write_file(file_path: str, content: str) -> str:
    """Writes content to a file, creating it if it doesn't exist."""
    try:
        dir_path = os.path.dirname(file_path)
        if dir_path:
            os.makedirs(dir_path, exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return "Successfully wrote " + str(len(content)) + " characters to " + file_path
    except Exception as e:
        return "Error writing to file '" + file_path + "': " + str(e)
