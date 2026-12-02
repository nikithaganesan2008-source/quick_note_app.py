import os
 
FILE_NAME = "notes.txt"
 
def add_note():
    note = input("Enter your note: ")
    with open(FILE_NAME, "a") as file:
        file.write(note + "\n")
    print("Note saved successfully!")
 
def view_notes():
    if not os.path.exists(FILE_NAME):
        print("No notes found.")
        return
 
    print("\n----- Your Notes -----")
    with open(FILE_NAME, "r") as file:
        notes = file.readlines()
 
    if not notes:
        print("No notes available.")
    else:
        for index, note in enumerate(notes, start=1):
            print(f"{index}. {note.strip()}")
 
def clear_notes():
    with open(FILE_NAME, "w") as file:
        pass
    print("All notes cleared!")
 
while True:
    print("\n===== Quick Note Application =====")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Clear Notes")
    print("4. Exit")
 
    choice = input("Enter your choice: ")
 
    if choice == "1":
        add_note()
    elif choice == "2":
        view_notes()
    elif choice == "3":
        clear_notes()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
