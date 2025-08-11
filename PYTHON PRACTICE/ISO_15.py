import os
path="Z:\\Task Folder"
folder_name=input("Enter the name of the folder:")
full_path=os.path.join(path, folder_name)
if os.path.exists(full_path) and os.path.isdir(full_path):
    print(f"opening the folder '{folder_name}' ... ")
    contents=os.listdir(full_path)
    print("Contents of the folder:")
    for item in contents:
        print(item)
else:
    print(f"The folder '{folder_name}' does not exist at the specified path.")