import pandas as pd
import re
import os

df = pd.read_excel(r"C:\Users\a90009465\OneDrive - ONEVIRTUALOFFICE\Desktop\Test_Folder\Test_Excel.xlsx")

data = df.iloc[1, 1]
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

        # You can add further logic here to handle the subfolders or files inside them.
    else:
        print(f"Folder {input1} not found in {path}")

    # Check if div_fam folder exists
    if input2 in subfolders:
      subfolders1=os.listdir(os.path.join(path, input1,input2))
    #   print(subfolders1)
    else:
     print(f"Folder{input2} not found")

    #  check if project number exists
    files_in_task = []
    for folder in subfolders1:
                if f"{input1}-{input2}-{input3}" in folder:
                    files_in_task = os.listdir(os.path.join(path, input1, input2, folder))
                    print(*files_in_task, sep="\n")
                    break  # If the folder is found, no need to continue checking

            # If no folder with the project number is found
    if not files_in_task:
                    print("Folder with the project number not found")

else:
 print("The data from row 1, column 1 does not match the expected format. Please ensure it follows the format: YYYY-XXX-XXX-1234")

# Check for required files
required_files = [
                    'A&D_Log.xlsx', 
                    'Communications.doc',
                    'First Response Letter',
                    '.msg'
                ]
 # Initialize the required files status
required_files_found = {
                    'A&D_Log.xlsx': False,
                    'Communications.doc': False,
                    'First Response Letter PDF': False,
                    '.msg file': False
                }
# Loop through files and check for required ones
for file in files_in_task:
# Check for A&D_Log.xlsx
 if file == 'A&D_Log.xlsx':
     required_files_found['A&D_Log.xlsx'] = True
# Check for Communications.doc
if file == 'Communications.doc':
     required_files_found['Communications.doc'] = True
# Check for PDF with 'First Response Letter' in name
if file.endswith('.pdf') and 'First Response Letter' in file:
     required_files_found['First Response Letter PDF'] = True
# Check for .msg file
if file.endswith('.msg'):
     required_files_found['.msg file'] = True
print("\nRequired Files Status:")
for file_name, found in required_files_found.items():
                    status = "Present" if found else "Missing"
                    print(f"{file_name}: {status}")