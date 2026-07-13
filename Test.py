import os
import shutil

Extension_Map = {
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".gif" : "Images",
    ".mp4" : "Videos",
    ".mkv" : "Videos",
    ".mov" : "Videos",
    ".docx" : "Documents",
    ".pdf" : "Documents",
    ".txt" : "Documents",
    ".zip" : "Archive",
    ".rar" : "Archive"
}

files = os.listdir(".")

for file in files:
    
    if os.path.isdir(file) or file == "Test.py" or file == ".gitignore":
        continue

    name, extension = os.path.splitext(file)
    extension = extension.lower()
    
    if extension not in Extension_Map:
        target_folder = Extension_Map.get(extension, "Others Storage")
    else:
        target_folder = Extension_Map[extension]

    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    destination_folder = os.path.join(target_folder, file)

    count = 1
    new_name = file

    while os.path.exists(destination_folder):
        new_name = f"{name}({count}){extension}"

        destination_folder = os.path.join(target_folder, new_name)

        count+=1
    
    shutil.move(file, destination_folder)
    if (count > 1):
        print(f"Renamed and moved file {new_name} to the destination")
    else:
        print(f"Moved {file} to the destination")
    