import os

def add():
    n = input("Enter the name of contact to add: ")
    c = input("Enter the number of contact to add: ")

    if not c.isdigit():
        print("Incorrect number (must contain only digits)")
    elif len(c) != 11:
        print("Incorrect number (must be 11 digits)")
    else:
        print("Added successfully")
        with open("contact.txt", "a") as f:
            f.write(f"Name: {n}, Number: {c}\n")

def search():
    if not os.path.exists("contact.txt"):
        print("No contacts file found.")
        return

    with open("contact.txt", "r") as f:
        lines = f.readlines()  

    s = input("Enter the name to be searched: ")

    found = False
    for line in lines:
        if s.lower() in line.lower(): 
            print("-" * 20)
            print(line.strip())
            print("-" * 20)
            found = True

    if not found:
        print("Name not found.")


def delete():
    if not os.path.exists("contact.txt"):
        print("No contacts to delete.")
        return

    s = input("Enter the name to be removed: ")

    with open("contact.txt", "r") as f:
        lines = f.readlines()

    found = False
    with open("contact.txt", "w") as f:  
        for line in lines:
         
            if s.lower() not in line.lower():  
                f.write(line)   
            else:
                print(f"Removed: {line.strip()}")
                found = True

    if not found:
        print("Name not found.")

def main():
    print("Welcome to the Contact Management System")
    
    while True:
        print("\nOptions: 'add', 'search', 'delete', 'exit'")
        command = input("What do you want to do?: ").lower().strip()

        if command == "add":
            add()
        elif command == "search":
            search()
        elif command == "delete":
            delete()
        elif command == "exit":
            print("Exiting program...")
            break
        else:
            print("Invalid command. Please type 'add', 'search', or 'delete'.")

if __name__ == "__main__":
    main()



