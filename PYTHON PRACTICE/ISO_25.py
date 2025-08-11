import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill

# List of required files in the 'communication' folder (excluding .msg file)
required_files = [
    'A&D log',
    'First Response Letter.pdf',
    'Communications.doc'
]
task_folder_path="C:\\Users\\a90009465\\OneDrive - ONEVIRTUALOFFICE\\Desktop\\Test Folder"
def check_task_folder(task_folder_path):
    # Path to the 'communication' folder within the task folder
    communication_folder_path = os.path.join(task_folder_path, 'Communications')
    
    # Check if 'communication' folder exists
    if not os.path.exists(communication_folder_path):
        return task_folder_path, 'Error: communication folder not found', []
    
    # Get the list of files in the 'communication' folder
    files_in_communication = os.listdir(communication_folder_path)
    print(files_in_communication)
    
    # Prepare the result for this folder
    task_results = []
    
    # Check for each required file
    for file in required_files:
        if file in files_in_communication:
            task_results.append((file, 'Present', 'green'))  # Mark as green if present
        else:
            task_results.append((file, 'Missing', 'red'))  # Mark as red if missing
    
    # Check for any .msg file (specific to .msg file extension)
    msg_files = [f for f in files_in_communication if f.endswith('.msg')]
    if msg_files:
        task_results.append(('Outlook .msg file', 'Present', 'green'))
    else:
        task_results.append(('Outlook .msg file', 'Missing', 'red'))
    
    return task_folder_path, task_results
base_dir = "C:\\Users\\a90009465\\OneDrive - ONEVIRTUALOFFICE\\Desktop"
output_excel_file = "C:\\Users\\a90009465\\OneDrive - ONEVIRTUALOFFICE\\Desktop\\report.xlsx"
def generate_report(base_dir, output_excel_file):
    # Create a workbook and worksheet
    wb = Workbook()
    ws = wb.active
    ws.title = "Task Folder Report"
    
    # Define column headers
    headers = ['Task Folder', 'File Name', 'Status']
    ws.append(headers)
    
    # Create a green fill for "Present" and red fill for "Missing"
    green_fill = PatternFill(start_color='00FF00', end_color='00FF00', fill_type='solid')
    red_fill = PatternFill(start_color='FF0000', end_color='FF0000', fill_type='solid')
    
    # Iterate through all task folders in the base directory and collect the results
    # for task_folder in os.listdir(base_dir):
    #     task_folder_path = os.path.join(base_dir, task_folder)
    if os.path.isdir(task_folder_path):
            print(f"Checking task folder: {task_folder_path}")
            task_folder_name, task_results = check_task_folder(task_folder_path)
            
            # For each file in the task folder, add a row to the report
            for file_name, status, color in task_results:
                ws.append([task_folder_name, file_name, status])
                
                # Apply the green or red color fill to the Status column
                if color == 'green':
                    ws[-1][2].fill = green_fill
                elif color == 'red':
                    ws[-1][2].fill = red_fill
    
    # Save the workbook to the specified Excel file
    wb.save(output_excel_file)
    print(f"Report generated successfully: {output_excel_file}")

# Set the base directory where all task folders are located
base_directory = "C:\\Users\\a90009465\\OneDrive - ONEVIRTUALOFFICE\\Desktop\\Test Folder"  # Replace with the path to your task folders

# Set the output Excel file name
output_excel_file = 'detailed_task_folder_report.xlsx'

# Run the check and generate the Excel report
generate_report(base_directory, output_excel_file)
