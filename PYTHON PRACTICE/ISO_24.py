import os

# List of required files in the 'communication' folder (excluding .msg file)
required_files = [
    'A&D log',
    'First Response Letter.pdf',
    'communications.doc'
]
task_folder_path="Z://Task Folder//2025//IAT-PNE//2025-IAT-PNE-0014 (PNE230063 10 feet AIRCUBE_CANADA)"
def check_task_folder(task_folder_path):
    # Path to the 'communication' folder within the task folder
    communication_folder_path = os.path.join(task_folder_path, 'Communications')
    
    # Check if 'communication' folder exists
    if not os.path.exists(communication_folder_path):
        print(f"Error: 'communication' folder not found in {task_folder_path}")
        return False

    # Get the list of files in the 'communication' folder
    files_in_communication = os.listdir(communication_folder_path)
    
    # Check for the presence of each required file
    missing_files = []
    for file in required_files:
        if file not in files_in_communication:
            missing_files.append(file)
    
    # Check for any .msg file (specific to .msg file extension)
    msg_files = [f for f in files_in_communication if f.endswith('.msg')]
    if not msg_files:
        missing_files.append('Outlook .msg file')
    
    # Output results
    if missing_files:
        print(f"Missing files in 'communication' folder in {task_folder_path}: {', '.join(missing_files)}")
        return False
    else:
        print(f"All required files are present in 'communication' folder in {task_folder_path}")
        return True

def check_all_task_folders(base_dir):
    # Iterate through all task folders in the base directory
    for task_folder in os.listdir(base_dir):
        task_folder_path = os.path.join(base_dir, task_folder)
        if os.path.isdir(task_folder_path):
            print(f"Checking task folder: {task_folder_path}")
            check_task_folder(task_folder_path)
        else:
            print(f"Skipping non-folder: {task_folder_path}")

# # Set the base directory where all task folders are located
# base_directory = "/path/to/task_folders"  # Replace with the path to your task folders

# # Run the check for all task folders
# check_all_task_folders(base_directory)
