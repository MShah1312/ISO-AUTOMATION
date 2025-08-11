import pandas as pd
import re
import os
import openpyxl
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

# Read the Excel file
df = pd.read_excel("C:\\Users\\a90009465\\Downloads\\Test_Excel.xlsx")
 
# Accessing the data at row index 1 and column index 1
data = df['Task No.'][0]
print(f"Data at row 1, column 1: {data}")
 
# Define the pattern (expecting the format: YYYY-ABC-DEF-1234)
pattern = r"(\d{4})-([A-Z]+)-([A-Z]+)-(\d+)"
 
# Search for the pattern in the data fetched from the Excel file
matches = re.match(pattern, data)
 
# Check if the regex matches
if matches:
    # Extract the matched groups
    year, div, fam, project_number = matches.groups()
    div_fam = div + "-" + fam
    input1 = year
    input2 = div_fam
    input3 = project_number
 
# Define the task folder path
    # path = "Z:\\Task Folder"
    path="C:\\Users\\a90009465\\OneDrive - ONEVIRTUALOFFICE\\Desktop\\Test_Folder\\TASK FOLDER"
 
    # Check if the year folder exists
    if input1 in os.listdir(path):
        # List the subfolders in the year folder
        subfolders = os.listdir(os.path.join(path, input1))
        # print(f"Subfolders in {input1}: {subfolders}")
 
        # Check if div_fam folder exists
        if input2 in subfolders:
            subfolders1 = os.listdir(os.path.join(path, input1, input2))
            # print(f"Subfolders in {input2}: {subfolders1}")
        else:
            print(f"Folder {input2} not found")
 
        # Check if project number folder exists
 
        for folder in subfolders1:
            if f"{input1}-{input2}-{input3}" in folder:
                files_in_task = os.listdir(os.path.join(path, input1, input2, folder))
                print(f"Files in {folder}:")
                print(*files_in_task, sep="\n")
                break  # If the folder is found, no need to continue checking
 
        # If no folder with the project number is found
        if not files_in_task:
            print("Folder with the project number not found")
    else:
                print(f"Folder {input1} not found in {path}")
else:
    print("The data from row 1, column 1 does not match the expected format. Please ensure it follows the format: YYYY-XXX-XXX-1234")
 
# Now check for required files in the communications folder
x="Communications"
y="Inputs"
z="Output"
w="Reference"
       
if x in files_in_task:
    files_communication_folder=os.listdir(os.path.join(os.path.join(path,input1,input2),folder,x))
    print(*files_communication_folder, sep="\n")
else:
    print("Communications are missing")
    files_communication_folder = []
 
# Initialize the 'FRL' column to 'Missing'
df.at[0, 'FRL'] = "Missing"
 
# Check if any file in the folder contains "First Response Letter" and is a PDF
if any("First Response Letter" in file and file.endswith('.pdf') for file in files_communication_folder):
    df.at[0, 'FRL'] = "Present"
else:
    df.at[0, 'FRL'] = "Missing"
if ("A&D_Log" in file and file.endwith('.xlsx')for file in files_communication_folder):
    df.at[0, 'A&D Log sheet'] = "Present"
else:
    df.at[0, 'A&D Log sheet'] = "Missing"   
if any(file.endswith('.msg') for file in files_communication_folder):
    df.at[0, 'FRL mail'] = "Present"
else:
     df.at[0, 'FRL mail'] = "Missing"

# Define the function to check data from a specific row
def check_data_from_row(start_row=11):
    return df.iloc[start_row:].notna().any(axis=1).any()

# Update the 'Comments' column based on the data check
if check_data_from_row(11):
    df.at[0, 'Comments'] = "A_D_Log_Filled"
else:
    df.at[0, 'Comments'] = "A&D_Log_blank"

print("Updated DataFrame:")
print(df)

df.to_excel("C:\\Users\\a90009465\\Downloads\\Test_Excel.xlsx", index=False)
 
# Load the workbook and select the active sheet
wb = load_workbook("C:\\Users\\a90009465\\Downloads\\Test_Excel.xlsx")
ws = wb.active
 
# Define the fill colors
green_fill = PatternFill(start_color='00FF00', end_color='00FF00', fill_type='solid')
red_fill = PatternFill(start_color='FF0000', end_color='FF0000', fill_type='solid')
orange_fill = PatternFill(start_color='FFA500', end_color='FFA500', fill_type='solid')
 
# Find the column index of 'FRL' dynamically
frl_col_index = df.columns.get_loc('FRL') + 1  # +1 because openpyxl uses 1-based indexing
A_D_Log_index = df.columns.get_loc('A&D Log sheet') + 1
mail_index = df.columns.get_loc('FRL mail') +1
comment_index=df.columns.get_loc('Comments') + 1
 
# Apply the fill color based on the 'FRL' column value
if df.at[0, 'FRL'] == "Present" :
    ws.cell(row=2, column=frl_col_index).fill = green_fill  # Assuming 'FRL' is in row 2
else:
    ws.cell(row=2, column=frl_col_index).fill = red_fill  # Assuming 'FRL' is in row 2

if df.at[0, 'A&D Log sheet'] == "Present":
     ws.cell(row=2, column=A_D_Log_index).fill = green_fill
else:
      ws.cell(row=2, column=A_D_Log_index).fill = red_fill
if  df.at[0, 'FRL mail'] == "Present":
     ws.cell(row=2, column=mail_index).fill = green_fill
else:
     ws.cell(row=2, column=mail_index).fill = red_fill

if df.at[0, 'Comments'] == "A&D_Log_blank":
   ws.cell(row=2, column=comment_index).fill = orange_fill

 
wb.save("C:\\Users\\a90009465\\Downloads\\Test_Excel.xlsx")
 
 
# Print the DataFrame to check the 'FRL' column value
print("Updated DataFrame:")