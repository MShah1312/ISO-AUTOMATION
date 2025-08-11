import pandas as pd
import re
import os
import openpyxl
from openpyxl import load_workbook
from openpyxl.styles import PatternFill


# Initialize task_results as an empty list
# task_results = []

# try:
# Read the Excel file
df = pd.read_csv("C:\\Users\\a90009465\\Downloads\\Test_Excel_1.csv")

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
    files_communication_folder = []

# required_files = [
#     'A&D_Log.xlsx', 
#     'Communications.doc',
#     'First Response Letter'in '.pdf',
#     '.msg'
# ]

# ------------------------------------------------------------------------------------------------------------------------
    # Update the DataFrame with task results
# for result in task_results:
#         files_communication_folder, status, color = result
        
#         if "First Response Letter" in files_communication_folder and status == "Present":
#             df.at[0, 'FRL'] = "Present" 
#         else:
#             df.at[0,'FRL'] = "Missing"
            
        
        # if "Outlook .msg file" in file_name and status == "Present":
        #     df.at[2, 'FRL mail'] = "Present"
            
        
        # if "A&D_Log.xlsx" in file_name and status == "Present":
        #     df.at[2, 'A&D Log sheet'] = "Present"
    
        # Save the updated DataFrame back to the Excel file

# Initialize the 'FRL' column to 'Missing'
df.at[0, 'FRL'] = "Missing"

# # Debugging: Print task_results
# print("Task Results:")
# print(task_results)

# # Update the DataFrame with task results
# for result in task_results:
#     files_communication_folder, status, color = result

#     # Debugging: Print each result
#     print("Processing result:")
#     print(f"Files: {files_communication_folder}, Status: {status}, Color: {color}")
    
    # Check if any file in the folder contains "First Response Letter" and is a PDF
if any("First Response Letter" in file and file.endswith('.pdf') for file in files_communication_folder):
    df.at[0, 'FRL'] = "Present" 


else:
    df.at[0, 'FRL'] = "Missing"
    

# Print the DataFrame to check the 'FRL' column value
print("Updated DataFrame:")
print(df)



df.to_csv("C:\\Users\\a90009465\\Downloads\\Test_Excel_1.csv", index=False)
      

# except Exception as e:
#       print(f"An error occurred: {e}")