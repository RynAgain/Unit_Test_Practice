"""
File Operations Module
Various file I/O functions for unit testing practice.
"""

import os
import json
import csv
from pathlib import Path

def read_text_file(filepath):
    """Read content from a text file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()

def write_text_file(filepath, content):
    """Write content to a text file."""
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(content)
        return True
    except Exception as e:
        raise IOError(f"Failed to write file: {e}")

def append_to_file(filepath, content):
    """Append content to a text file."""
    try:
        with open(filepath, 'a', encoding='utf-8') as file:
            file.write(content)
        return True
    except Exception as e:
        raise IOError(f"Failed to append to file: {e}")

def count_lines_in_file(filepath):
    """Count the number of lines in a file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as file:
        return sum(1 for line in file)

def get_file_size(filepath):
    """Get the size of a file in bytes."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    return os.path.getsize(filepath)

def create_directory(directory_path):
    """Create a directory if it doesn't exist."""
    try:
        os.makedirs(directory_path, exist_ok=True)
        return True
    except Exception as e:
        raise OSError(f"Failed to create directory: {e}")

def list_files_in_directory(directory_path, extension=None):
    """List all files in a directory, optionally filtered by extension."""
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")
    
    if not os.path.isdir(directory_path):
        raise NotADirectoryError(f"Path is not a directory: {directory_path}")
    
    files = []
    for filename in os.listdir(directory_path):
        filepath = os.path.join(directory_path, filename)
        if os.path.isfile(filepath):
            if extension is None or filename.endswith(extension):
                files.append(filename)
    
    return sorted(files)

def copy_file(source_path, destination_path):
    """Copy a file from source to destination."""
    import shutil
    
    if not os.path.exists(source_path):
        raise FileNotFoundError(f"Source file not found: {source_path}")
    
    try:
        shutil.copy2(source_path, destination_path)
        return True
    except Exception as e:
        raise IOError(f"Failed to copy file: {e}")

def delete_file(filepath):
    """Delete a file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    try:
        os.remove(filepath)
        return True
    except Exception as e:
        raise OSError(f"Failed to delete file: {e}")

def read_json_file(filepath):
    """Read and parse a JSON file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return json.load(file)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON format: {e}")

def write_json_file(filepath, data):
    """Write data to a JSON file."""
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        raise IOError(f"Failed to write JSON file: {e}")

def read_csv_file(filepath):
    """Read a CSV file and return list of dictionaries."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    try:
        with open(filepath, 'r', encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file)
            return list(reader)
    except Exception as e:
        raise IOError(f"Failed to read CSV file: {e}")

def write_csv_file(filepath, data, fieldnames):
    """Write data to a CSV file."""
    try:
        with open(filepath, 'w', encoding='utf-8', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        return True
    except Exception as e:
        raise IOError(f"Failed to write CSV file: {e}")

def get_file_extension(filepath):
    """Get the file extension from a filepath."""
    return Path(filepath).suffix.lower()

def is_file_empty(filepath):
    """Check if a file is empty."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    return os.path.getsize(filepath) == 0

def backup_file(filepath, backup_suffix=".bak"):
    """Create a backup copy of a file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    backup_path = filepath + backup_suffix
    return copy_file(filepath, backup_path)

def find_files_by_pattern(directory_path, pattern):
    """Find files matching a pattern in a directory."""
    import glob
    
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")
    
    search_pattern = os.path.join(directory_path, pattern)
    return glob.glob(search_pattern)

def get_file_modification_time(filepath):
    """Get the last modification time of a file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    return os.path.getmtime(filepath)