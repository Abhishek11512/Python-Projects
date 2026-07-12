import os
import shutil

files = os.listdir(".")

for file in files:
    
    if os.path.isdir(file) or file == "Test.py":
        continue

    name, extension_fetch = os.path.splitext(file)
    extension_fetch=extension_fetch.lower()

    if extension_fetch == ".txt":
        target_folder = "Text Storage"
    elif extension_fetch == ".pdf":
        target_folder = "PDF Storage"
    else:
        target_folder = "Others Storage"

    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    destination_folder = os.path.join(target_folder, file)

    count = 1
    new_name = file

    while os.path.exists(destination_folder):
        new_name = f"{name}({count}){extension_fetch}"

        destination_folder = os.path.join(target_folder, new_name)

        count+=1
    
    shutil.move(file, destination_folder)
    if (count > 1):
        print(f"Reanmed file to {new_name}")
    else:
        print(f"Moved {file} to the destination")
    