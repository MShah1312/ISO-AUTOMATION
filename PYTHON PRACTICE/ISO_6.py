import os
path="C:\\Users\\a90009465\\Desktop\\LEARNING DOCUMENTS"
count=0

for x in os.scandir(path):
    if x.is_file():
        count+=1;
print("Number of files :",count)
cfolders=len(list(os.walk(path)))
print("Number of folders :",cfolders)


list_of_files=os.listdir(path)

for file_name in list_of_files:
    print(file_name)