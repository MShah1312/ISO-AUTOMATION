import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill

# Define the ideal files
ideal_files = [
    "A&D log.xls",
    "First Response Letter.doc",
    "First Response Letter.pdf"
]

def list_files(folder):
    file_list = []
    for root, dirs, files in os.walk(folder):
        for file in files:
            file_list.append(file)
    return set(file_list)


def compare_folders(existing_folder, ideal_files):
    existing_files = list_files(existing_folder)

    comparison_result = []
    for file in ideal_files:
        if file in existing_files:
            comparison_result.append((file, "Present"))
        else:
            comparison_result.append((file, "Missing"))

    return comparison_result

def generate_excel_report(comparison_result, output_file):
    wb = Workbook()
    ws = wb.active
    ws.title = "Comparison Report"

    # Define header
    ws.append(["File Name", "Status"])

    # Define fill colors
    green_fill = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
    red_fill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")

    # Add data to the worksheet
    for file, status in comparison_result:
        row = [file, status]
        ws.append(row)
        if status == "Present":
            ws[f"B{ws.max_row}"].fill = green_fill
        else:
            ws[f"B{ws.max_row}"].fill = red_fill

    # Save the workbook
    wb.save(output_file)

existing_folder = 'path/to/existing/folder'
output_file = 'comparison_report.xlsx'

comparison_result = compare_folders(existing_folder, ideal_files)
generate_excel_report(comparison_result, output_file)

print(f"Comparison report saved to {output_file}")