import os

# Function to create a file and save contact details
def create_file(file_path):
    # Check if file exists
    if not os.path.exists(file_path):
        with open(file_path, 'w') as file:
            print(f"File created at {file_path}")
    else:
        print(f"File already exists at {file_path}")

# Function to save a new contact to the file
def add_contact(file_path, name, phone):
    with open(file_path, 'a') as file:  # Open file in append mode
        file.write(f"{name},{phone}\n")  # Save name and phone number as a comma-separated line
        print(f"Contact {name} with phone {phone} added successfully!")

# Function to display all contacts from the file
def display_contacts(file_path):
    if not os.path.exists(file_path):  # Check if the file exists
        print("No contacts found.")
        return

    with open(file_path, 'r') as file:  # Open file in read mode
        contacts = file.readlines()  # Read all lines in the file

        if not contacts:  # If the file is empty
            print("No contacts found.")
            return 

        print("\nContacts List:")
        for contact in contacts:
            name, phone = contact.strip().split(',')  # Split each line by comma
            print(f"Name: {name}, Phone: {phone}")

# Main function to run the program
def main():
    file_path = "E:/contacts.txt"  # Path to save contacts file

    # Create the file if it does not exist
    create_file(file_path)

    while True:
        print("\nMenu:")
        print("1. Add a new contact")
        print("2. Display all contacts")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter name: ")
            phone = input("Enter phone number: ")
            add_contact(file_path, name, phone)

        elif choice == '2':
            display_contacts(file_path)

        elif choice == '3':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main()

