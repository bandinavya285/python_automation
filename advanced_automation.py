import os
import shutil
import logging
from datetime import datetime

# 1. Setup Logging Config
logging.basicConfig(
    filename='file_operations.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Extension categories for sorting
FILTERS = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx', '.csv'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov'],
    'Archives': ['.zip', '.tar', '.rar', '.7z']
}

def get_valid_directory():
    """Prompts user for a path and validates it."""
    while True:
        path = input("\nEnter the absolute path of the target folder: ").strip()
        if os.path.exists(path) and os.path.isdir(path):
            return path
        print("❌ Invalid directory! Please try again.")

# --- TASK 1: SORT FILES ---
def sort_files(directory):
    print(f"\n🔄 Sorting files in: {directory}")
    logging.info(f"Started sorting operation in: {directory}")
    
    try:
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    except Exception as e:
        print(f"❌ Error reading directory: {e}")
        return

    for file in files:
        file_path = os.path.join(directory, file)
        _, ext = os.path.splitext(file)
        ext = ext.lower()

        # Determine destination folder
        dest_folder = 'Others'
        for folder_name, extensions in FILTERS.items():
            if ext in extensions:
                dest_folder = folder_name
                break

        dest_dir = os.path.join(directory, dest_folder)
        
        try:
            if not os.path.exists(dest_dir):
                os.makedirs(dest_dir)
            
            shutil.move(file_path, os.path.join(dest_dir, file))
            print(f"✅ Moved: {file} -> {dest_folder}/")
            logging.info(f"Moved '{file}' to '{dest_folder}/'")
        except Exception as e:
            print(f"❌ Failed to move {file}: {e}")
            logging.error(f"Error moving '{file}': {e}")

# --- TASK 2: BULK RENAME FILES ---
def rename_files(directory):
    prefix = input("Enter the prefix for renaming (e.g., 'Project_Task'): ").strip()
    if not prefix:
        print("❌ Prefix cannot be empty.")
        return

    print(f"\n🔄 Renaming files in: {directory}")
    logging.info(f"Started renaming operation in: {directory} with prefix '{prefix}'")

    try:
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        # Sort files to maintain consistent ordering
        files.sort()
    except Exception as e:
        print(f"❌ Error reading directory: {e}")
        return

    for index, file in enumerate(files, start=1):
        file_path = os.path.join(directory, file)
        _, ext = os.path.splitext(file)
        
        # Format: Prefix_001.ext, Prefix_002.ext, etc.
        new_name = f"{prefix}_{index:03d}{ext}"
        new_path = os.path.join(directory, new_name)

        try:
            os.rename(file_path, new_path)
            print(f"✅ Renamed: {file} -> {new_name}")
            logging.info(f"Renamed '{file}' to '{new_name}'")
        except Exception as e:
            print(f"❌ Failed to rename {file}: {e}")
            logging.error(f"Error renaming '{file}': {e}")

# --- TASK 3: SAFELY DELETE SPECIFIC FILES ---
def delete_files(directory):
    print("\n⚠️ WARNING: Deletion is permanent!")
    ext_to_delete = input("Enter the file extension to delete (e.g., '.tmp' or '.txt'): ").strip().lower()
    
    if not ext_to_delete.startswith('.'):
        ext_to_delete = '.' + ext_to_delete

    # Prevent accidental destruction of critical source code files
    if ext_to_delete in ['.py', '.java', '.c']:
        confirm = input(f"❗ Are you sure you want to delete code files ({ext_to_delete})? (yes/no): ").strip().lower()
        if confirm != 'yes':
            print("Operation canceled.")
            return

    try:
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    except Exception as e:
        print(f"❌ Error reading directory: {e}")
        return

    deleted_count = 0
    for file in files:
        if file.lower().endswith(ext_to_delete):
            file_path = os.path.join(directory, file)
            try:
                os.remove(file_path)
                print(f"🗑️ Deleted: {file}")
                logging.info(f"Permanently deleted: {file_path}")
                deleted_count += 1
            except Exception as e:
                print(f"❌ Could not delete {file}: {e}")
                logging.error(f"Error deleting '{file}': {e}")

    print(f"\n✨ Cleanup finished. Total files deleted: {deleted_count}")

# --- MAIN MENU INTERFACE ---
def main():
    print("=========================================")
    print("🤖  MULTI-PURPOSE PYTHON AUTOMATION SCRIPT 🤖")
    print("=========================================")
    
    target_dir = get_valid_directory()

    while True:
        print("\n--- SELECT AN AUTOMATION TASK ---")
        print("1. Sort files into organized folders (by extension)")
        print("2. Bulk rename all files (adds sequential numbering)")
        print("3. Delete files based on an extension (cleanup)")
        print("4. Change target folder")
        print("5. Exit Script")
        
        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == '1':
            sort_files(target_dir)
        elif choice == '2':
            rename_files(target_dir)
        elif choice == '3':
            delete_files(target_dir)
        elif choice == '4':
            print("\nChanging target directory...")
            target_dir = get_valid_directory()
        elif choice == '5':
            print("\n👋 Exiting automation toolkit. Have a great day!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()