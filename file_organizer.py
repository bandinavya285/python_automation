import os
import logging

# 1. Setup Logging (This creates a text file log of everything that happens)
logging.basicConfig(
    filename='file_automation.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. Define how files should be sorted based on their extensions
EXTENSION_MAPPING = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Videos': ['.mp4', '.mkv', '.avi'],
    'Archives': ['.zip', '.tar', '.rar', '.gz']
}

def organize_folder(target_directory):
    # Check if the folder path exists
    if not os.path.exists(target_directory):
        print("❌ Error: That folder path does not exist.")
        logging.error(f"Directory not found: {target_directory}")
        return

    print(f"🔄 Scanning folder: {target_directory}...")
    logging.info(f"Started organizing: {target_directory}")

    try:
        items = os.listdir(target_directory)
    except Exception as e:
        print(f"❌ Cannot read folder: {e}")
        logging.error(f"Read error: {e}")
        return

    # Loop through every file inside the folder
    for item in items:
        item_path = os.path.join(target_directory, item)

        # Ignore subfolders; only sort individual files
        if os.path.isdir(item_path):
            continue

        # Find the file extension (.jpg, .pdf, etc.)
        _, extension = os.path.splitext(item)
        extension = extension.lower()

        # Decide which folder it belongs to
        destination_folder_name = 'Others'
        for folder_name, extensions in EXTENSION_MAPPING.items():
            if extension in extensions:
                destination_folder_name = folder_name
                break

        # Setup paths for the new sorted folder
        destination_dir = os.path.join(target_directory, destination_folder_name)
        new_item_path = os.path.join(destination_dir, item)

        # Use Try-Except block to handle errors gracefully
        try:
            if not os.path.exists(destination_dir):
                os.makedirs(destination_dir)
                logging.info(f"Created folder: {destination_dir}")

            # Move the file to its new folder
            os.rename(item_path, new_item_path)
            print(f"✅ Moved: {item} -> {destination_folder_name}/")
            logging.info(f"Moved '{item}' to '{destination_folder_name}/'")

        except Exception as e:
            print(f"❌ Error moving {item}: {e}")
            logging.error(f"Failed to move '{item}': {e}")

    print("\n🎉 Done! Your files are organized. Check 'file_automation.log' for details.")

# This triggers when you run the script
if __name__ == "__main__":
    print("--- 🤖 Python File Organizer Automation 🤖 ---\n")
    # Asks you for the folder path
    user_path = input("Paste the path of the folder you want to organize: ").strip()
    organize_folder(user_path)