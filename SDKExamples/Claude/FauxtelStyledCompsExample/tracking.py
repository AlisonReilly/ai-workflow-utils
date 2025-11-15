"""
Tracking module for managing conversion progress.
Keeps track of which files have been processed to avoid reprocessing.
"""
import os

TRACKING_FILE = ".sdk-conversion-progress.txt"

def load_tracking():
    """
    Load already processed files from tracking file.

    Returns:
        set: Set of file paths that have been processed
    """
    if os.path.exists(TRACKING_FILE):
        with open(TRACKING_FILE, 'r') as f:
            return set(line.strip() for line in f.readlines())
    return set()

def mark_as_processed(file_path):
    """
    Mark a file as processed in tracking file.

    Args:
        file_path: Path to the file that was successfully processed
    """
    with open(TRACKING_FILE, 'a') as f:
        f.write(f"{file_path}\n")

def reset_tracking():
    """Remove the tracking file to start fresh."""
    if os.path.exists(TRACKING_FILE):
        os.remove(TRACKING_FILE)
        return True
    return False
