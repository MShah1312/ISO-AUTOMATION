import os
import re
input=input("Enter task number:")

pattern=r"(\d{4})-([A-Z]+)-([A-Z]+)-(\d+)"
matches=re.match(pattern, input)
year, div, fam, project_number = matches.groups()
# print ("year is",year)
# print ("div is",div)
# print ("FAM code is",fam)
# print ("project number is",project_number) 
div_fam= div +"-"+ fam 
# print(div_fam)

input1=year
input2= div_fam
input3=project_number

path="Z:\\Task Folder"
# print(os.listdir(path))
a=os.listdir(path)
# print(*a, sep= "\n")
if input1 in a:
    b=os.listdir(os.path.join(path, input1))
    # print(*b, sep="\n")
else:
     print("folder not found")
 
if input2 in b:
    c=os.listdir(os.path.join(path,input1,input2))
    print(*c, sep="\n")
else: 
     print("Folder not found")



for folder in c:
    if f"{input1}-{input2}-{input3}" in folder:
        d=os.listdir(os.path.join(os.path.join(path,input1,input2),folder))
        print("this folder contains these subfolders:", *d, sep="\n")
        # print(folder)
        # print(os.path.join(os.path.join(path,input1,input2),folder))
        break
    #else:
        #print("folder not found")
x="Communications"
y="Inputs"
z="Output"
w="Reference"
if x in d:
    f=os.listdir(os.path.join(os.path.join(path,input1,input2),folder,x))
    print(*f, sep="\n")
else:
    print("Communications are missing")

if y in d:
    f=os.listdir(os.path.join(os.path.join(path,input1,input2),folder,y))
    print(*f, sep="\n")
else:
    print("Inputs are missing")

if z in d:
    f=os.listdir(os.path.join(os.path.join(path,input1,input2),folder,z))
    print(*f, sep="\n")
else:
    print("Outputs are missing")

if w in d:
    f=os.listdir(os.path.join(os.path.join(path,input1,input2),folder,w))
    print(*f, sep="\n")
else:
    print("Reference are missing")


      




    
     

    