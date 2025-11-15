"""
File writer module for writing converted files to disk.
Handles all file system operations for saving converted code.
"""
import os

def write_converted_files(file_path, component_code, css_code):
    """
    Write the converted component and CSS module files to disk.

    Args:
        file_path: Path to the original component file
        component_code: The converted component code
        css_code: The CSS module code

    Returns:
        bool: True if successful, False otherwise
    """
    # Generate file paths
    dir_name = os.path.dirname(file_path)
    base_name = os.path.basename(file_path)
    file_name_without_ext = os.path.splitext(base_name)[0]
    css_module_path = os.path.join(dir_name, f"{file_name_without_ext}.module.css")

    # Write the CSS module file
    print(f"✍️  Writing CSS module: {css_module_path}")
    try:
        with open(css_module_path, 'w', encoding='utf-8') as f:
            f.write(css_code)
    except Exception as e:
        print(f"❌ Error writing CSS module: {e}")
        return False

    # Update the component file
    print(f"✍️  Updating component: {file_path}")
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(component_code)
    except Exception as e:
        print(f"❌ Error updating component: {e}")
        return False

    return True

def read_file_content(file_path):
    """
    Read the content of a file.

    Args:
        file_path: Path to the file to read

    Returns:
        str: File content or None if error
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return None
