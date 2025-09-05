# Create an empty list to store names
names_list = []

# Ask the user to insert ten names
print("Please enter 10 names:")

for i in range(10):
    name = input(f"Enter name {i+1}: ")
    names_list.append(name)

# Ask the user for a name to be searched
search_name = input("Enter a name to search: ")

# Linear search for the name in the list
found = False
for i in range(len(names_list)):  # Using len(names_list) to be more general
    if names_list[i] == search_name:  # Use square brackets to access list elements
        print(f"Name '{search_name}' found at sequence no {i+1}.")
        found = True
        break

# If the name was not found, display an error message
if not found:
    print(f"Name '{search_name}' not found in the list.")
