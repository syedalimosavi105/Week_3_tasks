notes = {}
note_id = 1
def add_note(text):
    global note_id
    notes[note_id] = text
    print(f"Note added with ID: {note_id}")
    note_id += 1
def list_notes():
    if not notes:
        print("No notes available.")
    else:
        for nid, text in notes.items():
            print(f"{nid}: {text}")
def search_notes(keyword):
    found = False
    for nid, text in notes.items():
        if keyword.lower() in text.lower():
            print(f"{nid}: {text}")
            found = True
    if not found:
        print("No matching notes found.")
def delete_note(nid):
    if nid in notes:
        del notes[nid]
        print(f"Note {nid} deleted.")
    else:
        print("Note ID not found.")
while True:
    print("\n--- Notes Manager ---")
    print("1. Add Note")
    print("2. List Notes")
    print("3. Search Notes")
    print("4. Delete Note")
    print("5. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        text = input("Enter note: ")
        add_note(text)
    elif choice == "2":
        list_notes()
    elif choice == "3":
        keyword = input("Enter keyword to search: ")
        search_notes(keyword)
    elif choice == "4":
        try:
            nid = int(input("Enter note ID to delete: "))
            delete_note(nid)
        except ValueError:
            print("Invalid ID.")
    elif choice == "5":
        print("Exiting Notes Manager. Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
