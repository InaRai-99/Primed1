import os
cwd = os.getcwd()
files = os.listdir(cwd)
print("Files in the current directory:")
print(files)

from pathlib import Path
file_path = Path("example.txt")
if file_path.exists():
    print("File exists!")
else:
    print("File does not exist!")

import os
dir_name = "new_folder"
if not os.path.exists(dir_name):
    os.mkdir(dir_name)
    print("Directory created.")
else:
    print("Directory already exists!")
 
with open ("example.txt","r") as file:
    content = file.read()
    print("File content:")
    print(content)
    
with open("output.txt", "w") as file:
    file.write("This is an example of writing to a file.")
    print("Content written to the file.")

import os
full_path = os.path.join("folder", "file.txt")
print("Full path:", full_path)

from pathlib import Path
file_path = Path("doc.pdf")
print("File Extension:", file_path.suffix)
    
from pathlib import Path
file_path = Path("data.csv")
if file.suffix == ".txt":
    print("Text File")
elif file.suffix == ".csv":
    print("CSV File")
else:    
    print("Unknown File Type")

count = 10
while count > 0:
    print("Countdown:", count)
    count -= 2
else:
    print("Countdown complete!")
    
items = ["Melon", "Lemon", "Orange", "Grapes"]
for item in items:
    if item == "Lemon":
        print("Lemon found!")
        break
else:
    print("Lemon not found.")

try:
    with open("missing.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found.")
    
import os
try:
    os.rename("old.txt", "new.txt")
    print("File renamed.")
except FileNotFoundError:
    print("File to rename not found.")

from pathlib import Path
dir_path = Path(".")
for file in dir_path.iterdir():
    if file.is_file():
        print("File:", file.name)
        
import os
path_var = os.getenv("PATH")
print("PATH:", path_var)

from pathlib import Path
file = Path("newfile.txt")
file.touch()
print("File created.")

import os
try:
    os.remove("delete_me.txt")
    print("File deleted.")
except FileNotFoundError:
    print("File not found.")
    
from pathlib import Path
path = Path("some_folder")
if path.is_dir():
    print("It's a directory.")
else:
    print("Not a directory.")
    
import os
try:
    size = os.path.getsize("example.txt")
    print("File size:", size, "bytes")
except FileNotFoundError:
    print("File not found.")
    
from pathlib import Path
old_file = Path("oldname.txt")
new_file = Path("newname.txt")
try:
    old_file.rename(new_file)
    print("File renamed.")
except FileNotFoundError:
    print("File not found.")
    
import os
for root, dirs, files in os.walk("."):
    print("Root:", root)
    print("Directories:", dirs)
    print("Files:", files)