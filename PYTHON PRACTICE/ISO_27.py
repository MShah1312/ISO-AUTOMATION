import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill

required_files = [
    'A&D_Log.xlsx',
    'First Response Letter.pdf',
    'Communications.doc'
]

def check_task_folder(task_folder_path):
    communication_folder_path = os.path.join(task_folder_path, 'Communications')

    if not os.path.exists(communication_folder_path):
        return task_folder_path, 'Error: communication folder not found', []
    
    files_in_communication = os.listdir(communication_folder_path)
    print(files_in_communication)

    # Prepare the result for this folder
    task_results = []

    for file in required_files:
        if file in files_in_communication:
            task_results.append((file, 'Present', 'green'))  # Mark as green if present
        else:
            task_results.append((file, 'Missing', 'red'))  # Mark as red if missing

    msg_files = [f for f in files_in_communication if f.endswith('.msg')]
    if msg_files:
        task_results.append(('Outlook .msg file', 'Present', 'green'))
    else:
        task_results.append(('Outlook .msg file', 'Missing', 'red'))
    
    return task_folder_path, task_results

def generate_report(task_folder_path, output_excel_file):
    wb = Workbook()
    ws = wb.active
    ws.title = "Task Folder Report"
    headers = ['Task Folder', 'File Name', 'Status']
    ws.append(headers)

    green_fill = PatternFill(start_color='00FF00', end_color='00FF00', fill_type='solid')
    red_fill = PatternFill(start_color='FF0000', end_color='FF0000', fill_type='solid')

    if os.path.isdir(task_folder_path):
        print(f"Checking task folder: {task_folder_path}")
        task_folder_name, task_results = check_task_folder(task_folder_path)

        for file_name, status, color in task_results:
            ws.append([task_folder_name, file_name, status])

            # Accessing the last row (max_row) and applying color to the "Status" column
            if color == 'green':
                ws.cell(row=ws.max_row, column=3).fill = green_fill
            elif color == 'red':
                ws.cell(row=ws.max_row, column=3).fill = red_fill
    else:
        print("Task Folder not found")

    wb.save(output_excel_file)
    print(f"Report generated successfully: {output_excel_file}")

task_folder_path = "C:\\Users\\a90009465\\OneDrive - ONEVIRTUALOFFICE\\Desktop\\Test_Folder"
output_excel_file = "C:\\Users\\a90009465\\OneDrive - ONEVIRTUALOFFICE\\Desktop\\Test_Folder\\report.xlsx"
generate_report(task_folder_path, output_excel_file)

