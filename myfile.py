import os
import shutil

# create file
# o = open('demo.py', 'x')
# o.close()

w = open('demo.py', 'w')
w.write('print("new week")')
w.close

if os.path.exists('day.txt'):
    print("the file already exist")
else:
    n = open('day.txt', 'x')
    n.close()

a = open('day.txt', 'a')
a.write('my content')
a.close()


r = open('day.txt', 'r')
print(r.read())
r.close()

if os.path.exists('demo.html'):
    os.remove('demo.html')
else:
    print('the file does not exist')
    
#Create a single folder
os.mkdir("my_folder") 

    #  OR

# using conditions to creat a single folder
if os.path.exists('my_folder'):
    print('folder already exist')
else:
    os.mkdir('my_folder')
    print("create:my_folder")


# create nested folder(folder with another folder inside it)
os.makedirs("parent_folder/child_folder")

        # OR
        
# CREATING NESTED 
if os.path.exists('parent_folder'):
    print('folder already exist')
else:
    os.makedirs("parent_folder?child_folder")
    print("created:parent_folder")
    
    
  
# Remove an empty folder
os.rmdir("my_folder")

        #  OR

# using conditional statement to remove an empty folder
if os.path.exists('my_folder'):
    os.rmdir("my_folder")
    print("Removed:my_folder")
else:
    print("folder does not exist")



# remove a folder with file or subfolder
shutil.rmtree('parent_folder')


# using conditional statement to remove file or subfolder
if os.path.exist('parent_folder'):
    shutil.rmtree("parent_folder")
    print('Remove:parent_folder')
else:
    print('folder does not exist')

