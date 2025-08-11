# import re
# import os
# path="Z:\\Task Folder"
# str = "2024-OFA-WUX-0523" 
# x=str.split("-",1)
# print(x)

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

folder_name=year
full_path= os.path.join(path,folder_name)

if os.path.exists(full_path):
  contents=os.listdir(full_path)
  print("content of the folder:",contents)

else:
  print(f"The folder '{folder_name}' not exists.")