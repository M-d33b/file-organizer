"""
File Organizer - Automatically organizes files by type
Author: Your Name
Version: 1.0
"""

import os
import shutil
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    handlers=[
        logging.FileHandler("organizer.log"),
        logging.StreamHandler()
    ]
)

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".tar"],
    "Other": []
}

def get_category(extension):
    """Returns the category of a file based on its extension."""
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Other"

def organize_folder(folder_path):
    """Main function to organize all files in a folder."""
    
    if not os.path.exists(folder_path):
        logging.error(f"Folder not found: {folder_path}")
        return

    files = [f for f in os.listdir(folder_path) 
             if os.path.isfile(os.path.join(folder_path, f))]
    
    if not files:
        logging.info("No files found to organize.")
        return

    logging.info(f"Found {len(files)} files. Starting organization...")
    moved = 0

    for file in files:
        try:
            ext = os.path.splitext(file)[1]
            category = get_category(ext)
            
            dest_folder = os.path.join(folder_path, category)
            os.makedirs(dest_folder, exist_ok=True)
            
            src = os.path.join(folder_path, file)
            dest = os.path.join(dest_folder, file)
            
            shutil.move(src, dest)
            logging.info(f"Moved: {file} → {category}")
            moved += 1

        except Exception as e:
            logging.error(f"Failed to move {file}: {e}")

    logging.info(f"Done! {moved}/{len(files)} files organized.")

if __name__ == "__main__":
    print("=== File Organizer v1.0 ===")
    folder = input("Enter folder path: ")
    organize_folder(folder)