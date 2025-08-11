text="This is a trial\nThis is some text\n"
text1="Good Afternoon"
with open('C:\\Users\\a90009465\\Desktop\\TEST.txt','w') as file:
     file.write(text)

with open('C:\\Users\\a90009465\\Desktop\\TEST.txt','a') as file: 
     file.write(text1)     