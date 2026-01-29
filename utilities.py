import os
from datetime import datetime ,date,time,timedelta
from pathlib import Path
journals="journals"
if not os.path.exists(journals):
    os.mkdir(journals)





def createFile(newFile):
    print("print exit to exit the File")
    with open(f"journals\{newFile}.txt","w",encoding="utf-8") as f:
        now =datetime.now()
        f.write(f"{now.year}-{now.month}-{now.day}  {now.hour}:{now.minute}:{now.second}\n")
        while True:
            line=input()
            if line=="exit":
                break
            f.write(line + "\n")



def printFile(name):
    print(f"\n---------------------- printing {name.name}.txt ------------------------")
    with open(f"{name}", "r", encoding="utf-8") as f:
        print(f.read())






def ReadEntries():
    folder=Path(journals)
    files=[f for f in folder.iterdir() if f.is_file()]

    if not files:
        print("No files found in the folder.")
        return None
    try:
        for i,file in enumerate(files,1):
            print(f"{i}. {file.name}")
        choice =int(input("Choose a file number : "))
        if 1<=choice<=len(files):
            printFile(files[choice-1])
        else:
            print(f"Please enter a number between 1 and {len(files)}")
        
    except ValueError:
        print("Numbers only please")


def deleteFile():
    folder=Path(journals)
    files=[f for f in folder.iterdir() if f.is_file()]
    if not files:
        print("No files found in the folder.")
        return None
    try:
        for i,file in enumerate(files,1):
            print(f"{i}. {file.name}")
        choice =int(input("Choose a file number to delete: "))
        if 1<=choice<=len(files):
            files[choice-1].unlink()
            print("File deleted")
        else:
            print(f"Please enter a number between 1 and {len(files)}")
        
    except ValueError:
        print("Numbers only please")
