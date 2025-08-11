import os
path="Z:\\Task Folder"
count=0

for x in os.scandir(path):
    if x.is_file():
        count+=1;
print("Number of files :",count)

# for y in os.scandir(path):
#     if y.is_dir():
#         count+=1;
# print("Number of folders :",count)
# cfolders=len(list(os.walk(path)))
# print("Number of folders :",cfolders)


# list_of_files=os.listdir(path)

# for file_name in list_of_files:
#     print(file_name)

# cfolders=len(list(os.walk(path)))
# print("Number of folders :",cfolders)

# print(os.walk(path))

for ROOT, DIR, FILES in os.walk(path):
    for file in FILES:
        if file.endswith(('doc','xls','pdf')):
            print (file)