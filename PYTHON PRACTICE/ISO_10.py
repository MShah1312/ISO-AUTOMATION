import os
path="Z:\\Task Folder\\2024\\OFA-WUX"
for ROOT, DIR, FILES in os.walk(path):
    # excludes=['docx', 'doc']
    for file in FILES:
        if file.endswith(('xlsx','doc', 'pdf')):
         print (file)
         
            
            # for file1 in FILES:
            #   if file.endswith(('xlsx')):
            #    print (file1)
            # for file2 in FILES:
            #    if file.endswith(('pdf')):
            #     print (file2)
                # for directory in DIR:
                #    if not directory in excludes:
                #       print (directory)