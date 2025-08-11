import re
import os
folder=input("Enter folder name:")

# year=re.findall(r'\d{4}',folder)[0]
# famcode=re.findall(r'\d{12}',folder)[0]
# print(year)

path="Z:\\Task Folder"

pattern=r"(\d{4})-([A-Z]+)-([A-Z]+)-(\d+)"
matches=re.match(pattern, folder)
year, div, fam, project_number = matches.groups()
print ("year is",year)
print ("div is",div)
print ("FAM code is",fam)
print ("project number is",project_number)
# print("project discription is", project_dis)

folder_name=year
full_path= os.path.join(path,folder_name)
print("full_path is:", full_path)
if os.path.exists(full_path):
  contents=os.listdir(full_path)
  # print("content of the folder:",contents)

else:
  print(f"The folder '{folder_name}' not exists.")

folder_name_1=div + "-" + fam
full_path_1=os.path.join(full_path,folder_name_1)
print("full_path_1 is:",full_path_1)
if os.path.exists(full_path_1):
  contents=os.listdir(full_path_1)
  # print("content of the folder:",contents)

else:
  print(f"The folder '{folder_name_1}' not exists.")

folder_name_2=year+ "-" + div + "-" + fam + "-" + project_number 
full_path_2=os.path.join(full_path,folder_name_1,folder_name_2)
print("full_path_2 is:",full_path_2)
if os.path.exists(full_path_2):
  contents=os.listdir(full_path_2)
  print("content of the folder:",contents)

else:
  print(f"The folder '{folder_name_2}' not exists.")

