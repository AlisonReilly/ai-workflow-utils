import os
import json

def find_styled_components(root_dir, write_json=True, json_file="found_components.json"):
    """
    Recursively searches for files importing styled-components.
    Returns a list of objects: [{"sourceCode": filepath}, ...]
    Optionally writes results to a JSON file for visual reference.
    """
    found_files = []

    for subdir, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith(('.js', '.jsx', '.ts', '.tsx')):  # Only JS/TS files
                file_path = os.path.join(subdir, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "import styled from 'styled-components';" in content:
                            found_files.append({
                                "sourceCode": file_path
                            })
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")

    if write_json:
        with open(json_file, 'w', encoding='utf-8') as out_file:
            json.dump(found_files, out_file, indent=4)

    return found_files

# Adjust path: go up one level from .aiAssist to fauxtel-frontend/src
ROOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fauxtel-frontend", "src")

# Get the variable to work with
styled_components_files = find_styled_components(ROOT_DIR)

print(f"Found {len(styled_components_files)} files using styled-components.")
print(f"JSON visual reference written to '{'found_components.json'}'.")
