import os
import re
path="Z:\\Task Folder"

folders=os.listdir(path)
print(folders)

folder=input("folder name is:")

pattern=r"(\d{4})-([A-Z]+)-([A-Z]+)-(\d+)"
matches=re.match(pattern, folder)
year, div, fam, project_number = matches.groups()