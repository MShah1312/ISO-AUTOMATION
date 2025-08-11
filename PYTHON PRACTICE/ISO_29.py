import pandas as pd
import re
import os
import openpyxl
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
task_results = []

# try:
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
    path = "Z:\\Task Folder"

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
required_files = [
    'A&D_Log.xlsx', 
    'Communications.doc',
    'First Response Letter',
    '.msg'
]
for file in required_files:
    if file in files_communication_folder:
            task_results.append((file, 'Present', 'green'))  # Mark as green if present
    else:
        task_results.append((file, 'Missing', 'red'))  # Mark as red if missing

# Check for .msg files
    msg_files = [f for f in files_communication_folder if f.endswith('.msg')]
    if msg_files:
        task_results.append(('Outlook .msg file', 'Present', 'green'))
    else:
        task_results.append(('Outlook .msg file', 'Missing', 'red'))
# ------------------------------------------------------------------------------------------------------------------------
    # Update the DataFrame with task results
    for result in task_results:
        file_name, status, color = result
        
        if "First Response Letter" in file_name and status == "Present":
            df.at[1, 'FRL'] = "Present"
        else:
            df.at[1,'FRL'] = "Missing"
            
        
        # if "Outlook .msg file" in file_name and status == "Present":
        #     df.at[2, 'FRL mail'] = "Present"
            
        
        # if "A&D_Log.xlsx" in file_name and status == "Present":
        #     df.at[2, 'A&D Log sheet'] = "Present"
    
        # Save the updated DataFrame back to the Excel file
        df.to_excel("C:\\Users\\a90009465\\Downloads\\Test_Excel.xlsx")
      
            
# except Exception as e:
#       print(f"An error occurred: {e}")


    

    
