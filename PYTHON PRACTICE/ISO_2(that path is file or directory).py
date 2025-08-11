import os
path = "C:\\Users\\a90009465\\Desktop\\FOLDER"

if os.path.exists(path):
    print("That location exists")
    if os.path.isfile(path):
        print("That is a file")
    elif os.path.isdir(path):
        print("That is a directory")
else: 
    print("That location doesn't exist")