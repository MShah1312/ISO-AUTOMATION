import os
import glob
path="Z:\\Task Folder\\2024\\OFA-WUX\\2024-OFA-WUX-0879 (108677)"
list_of_files = sorted( filter( os.path.isfile,
                        glob.glob(path + '/**/*', recursive=True) ) )
# for file_path in list_of_files:
#     print(file_path) 
latest_file=max(list_of_files, key=os.path.getmtime)
print("Latest file is :")
print(latest_file)


