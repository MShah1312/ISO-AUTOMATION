def main():
    # open a file for writing & create it if it is not exist
    myfile=open("textfile.txt","w+")

    # open the file for appending text to the end
    myfile=open("textfile.txt","a+")
 

    # write some lines of data to the file
    for i in range(10):
        myfile.write("This is a new text \n")

    # close the file when done
    myfile.close()

    # open the file backup & read
    myfile=open("textfile.txt","r")
    if myfile.mode=='r':          # checking the file is open or not
      contents=myfile.read()
    print(contents)
