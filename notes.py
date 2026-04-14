import json
notes = dict()
def add_note(title, text):
    notes[title] = text
    print("Note successfully added!")

def update_notes():
    global notes
    with open('notes.json', 'r') as json_file:
        notes = json.load(json_file)

def display_notes():
    update_notes()
    if len(notes) == 0:
        print("No notes yet.")
    else:
        for title, text in notes.items():
            print(f"{title}: {text}")

def delete_note(title):
    if title in notes.keys():
        del notes[title]
        print(f'Note "{title}" deleted')
    else:
        print('Note does not exist')

def save_notes():
    with open("notes.json", "w") as file:
        json.dump(notes, file)

def main():
    while True:
        print("1. Add a note\n2. View all notes\n3. Delete note\n4. Back to main menu")
        choice = input("Choose an option: ")
        if choice == "1":
            note_title = input("Enter the note title: ")
            note_text = input("Enter the note text: ")
            add_note(note_title, note_text)
            save_notes()
        elif choice == "2":
            display_notes()
        elif choice == "3":
            update_notes()
            for title in notes.keys():
                print(title)
            title_to_del = input('Enter the title of the note to delete: ')
            delete_note(title_to_del)
            save_notes()
        elif choice == "4":
            break
        else:
            print("Invalid input. Please try again.")

main()