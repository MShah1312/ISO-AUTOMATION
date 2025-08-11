import os 
import os.path
# import glob
import time
path="Z:\\Task Folder\\2024\\OFA-PNB\\2024-OFA-PNB-183 (Smartbox)\\Communications\\A&D_Log.xlsx"
# list_of_files = sorted( filter( os.path.isfile,
#                         glob.glob(path + '/**/*', recursive=True) ) )
# # for file_path in list_of_files:
# #     print(file_path) 
# latest_file=max(list_of_files, key=os.path.getmtime)
# print("Latest file is :")
# print(latest_file)
# print(os.path.getmtime(path))
# print(x)
print(time.ctime(os.path.getmtime(path)))
print(time.ctime(os.path.getctime(path)))
print(time.ctime(os.path.getatime(path)))