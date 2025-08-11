import os
import re
import pandas as pd

input=input("Enter task number:")

pattern=r"(\d{4})-([A-Z]+)-([A-Z]+)-(\d+)"
matches=re.match(pattern, input)
year, div, fam, project_number = matches.groups()
# print ("year is",year)
# print ("div is",div)
# print ("FAM code is",fam)
# print ("project number is",project_number) 
div_fam= div +"-"+ fam 
# print(div_fam)

input1=year
input2= div_fam
input3=project_number

path="Z:\\Task Folder"
# print(os.listdir(path))
a=os.listdir(path)
# print(*a, sep= "\n")
if input1 in a:
    b=os.listdir(os.path.join(path, input1))
    # print(*b, sep="\n")
else:
     print("folder not found")
 
if input2 in b:
    c=os.listdir(os.path.join(path,input1,input2))
    # print(*c, sep="\n")
else: 
     print("Folder not found")



for folder in c:
    if f"{input1}-{input2}-{input3}" in folder:
        f=os.path.join(os.path.join(path,input1,input2),folder)
        d=os.listdir(os.path.join(os.path.join(path,input1,input2),folder))
        # print("this folder contains these subfolders:", *d, sep="\n")
        # print(folder)
        # print(os.path.join(os.path.join(path,input1,input2),folder))
        # break
    
def list_subfolders(main_folder):
    try:
        # List all items in the main folder and filter for directories
        subfolders = tuple(f for f in os.listdir(main_folder) if os.path.isdir(os.path.join(main_folder, f)))
        return subfolders
    except Exception as e:
        print(f"An error occurred: {e}")
        return ()

# Specify the main folder path here
main_folder_path = os.path.join(os.path.join(path,input1,input2),folder)
subfolders_tuple = list_subfolders(main_folder_path)

# Print the tuple of subfolders
print("Subfolders:", subfolders_tuple)

subfolder1=subfolders_tuple[0]
print(subfolder1)
path1=os.path.join(f,subfolder1)
print(path1)
Communications=os.listdir(path1)
print("Files in Communications are :", *Communications, sep="\n")
c_tuple=tuple(Communications)
print(c_tuple)
A_D=c_tuple[0]

 

      




    
     

    