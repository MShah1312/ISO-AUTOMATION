
import os
path ="C:\\Users\\a90009465\\Desktop\\LEARNING DOCUMENTS"
os.chdir(path)
Newfolder="Added Folder"
os.makedirs(Newfolder)

text="This is an added file\n"
with open('C:\\Users\\a90009465\\Desktop\\LEARNING DOCUMENTS\\Added Folder\\TEST.txt','w') as file:
     file.write(text)


