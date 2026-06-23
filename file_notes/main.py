def add_note():
    note = input("Enter a note: ")
    with open('notes.txt', 'a') as file:
        file.write(note + '\n')
    print("Note added to file.")
    
def view_notes():
    with open('notes.txt', 'r') as file:
        notes = file.readlines()
    if not notes:
        print("No notes found.")
    else:
        print("Notes:")
        for note in notes:
            print(note.strip())

def clear_notes():
    with open('notes.txt', 'w') as file:
        file.write('')
    print("All notes cleared.")
    
def main():
    while True:
        print("\nOptions:")
        print("1. Add a note")
        print("2. View notes")
        print("3. Clear notes")
        print("4. Exit")
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_note()
        elif choice == '2':
            view_notes()
        elif choice == '3':
            clear_notes()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")
            
main()