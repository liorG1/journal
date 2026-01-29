from utilities import createFile,ReadEntries,deleteFile

def menu():
    while True:
        try: 

            choice=int(input("""
    1. Create Entry
    2. Read Entries
    3. Delete Entry 
    4. Exit
            """))

            if(choice <1 or choice >4):
                print("Invalid number .. Enter number between 1-4 only !!")
                continue

            match(choice):
                case 1:
                    print ("Create Entry")
                    entry_name=input("Enter Entry name :")
                    if entry_name.isdigit():
                        print("Invalid name - numbers only")
                    else:
                        createFile(entry_name)

                case 2:
                    print("Read Entries")
                    ReadEntries()
                case 3:
                    print("Delete Entry ")
                    deleteFile()
                case 4:
                    print("Bye Bye !!!!!")
                    break
        except ValueError :
            print("Numbers Only")

menu()