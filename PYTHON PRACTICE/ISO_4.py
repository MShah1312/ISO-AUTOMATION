
try:
    with open('C:\\Users\\a90009465\\Desktop\\TEST.tx') as file:
        print(file.read())
except FileNotFoundError:
        print("That file was not found")