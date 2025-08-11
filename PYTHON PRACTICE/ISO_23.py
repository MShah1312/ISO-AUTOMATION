import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

# Define the required files
required_files = [
    "A&D log.xls",
    "First Response Letter.doc",
    "First Response Letter.pdf",
    ".msg"
]
folder_path="Z:\\Task Folder\\2025\\IAT-PNE\\2025-IAT-PNE-0014 (PNE230063 10 feet AIRCUBE_CANADA)\\Commun9ications"
# Function to check if the required files are present in a folder
def check_required_files(folder_path):
    files_in_folder = os.listdir(folder_path)
    missing_files = [file for file in required_files if file not in files_in_folder]
    
    return missing_files

# Function to write the result to an Excel file
def write_to_excel(folder_results, output_excel):
    # Create a dataframe with the folder names and the missing files
    df = pd.DataFrame(folder_results, columns=["Folder Name", "Missing Files"])
    
    # Save the dataframe to an Excel file
    df.to_excel(output_excel, index=False, engine='openpyxl')

    # Load the workbook and sheet
    wb = load_workbook(output_excel)
    ws = wb.active

    # Apply green color for folders with no missing files, red for folders with missing files
    green_fill = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
    red_fill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")

    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=2):
        folder_name = row[0].value
        missing_files = row[1].value
        if not missing_files:  # No missing files
            row[0].fill = green_fill
        else:  # Missing files
            row[0].fill = red_fill

    # Save the modified Excel file
    wb.save(output_excel)

# Main function to scan the directories and generate the report
def generate_report(folders_to_scan, output_excel="file_check_report.xlsx"):
    folder_results = []
    
    for folder in folders_to_scan:
        missing_files = check_required_files(folder)
        missing_files_str = ", ".join(missing_files) if missing_files else ""
        folder_results.append([folder, missing_files_str])
    
    write_to_excel(folder_results, output_excel)
    print(f"Report generated at {output_excel}")

# List of folders you want to check
folders_to_scan = [
    r"C:\path\to\folder1",  # Replace with the actual folder paths
    r"C:\path\to\folder2",
    r"C:\path\to\folder3",
]

# Generate the report
generate_report(folders_to_scan)
