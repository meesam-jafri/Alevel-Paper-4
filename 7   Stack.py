# Stack initialization
stack_size = 5
stack = [None] * stack_size  # Fixed size array
top = -1  # Pointer to the top of the stack

def is_full():
    return top == stack_size - 1

def is_empty():
    return top == -1

def push(item):
    global top
    if is_full():
        print("Stack is full. Cannot add more items.")
    else:
        top += 1
        stack[top] = item
        print(f"{item} has been added to the stack.")

def pop():
    global top
    if is_empty():
        print("Stack is empty. Cannot remove any items.")
    else:
        item = stack[top]
        top -= 1
        print(f"{item} has been removed from the stack.")
        return item

def display():
    if is_empty():
        print("Stack is empty.")
    else:
        print("Current stack:", [stack[i] for i in range(top + 1)])

def main():
    while True:
        print("\nOptions:")
        print("1. Push name onto stack")
        print("2. Pop name from stack")
        print("3. Display stack")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == '1':
            name = input("Enter name to push onto stack: ")
            push(name)
        elif choice == '2':
            pop()
        elif choice == '3':
            display()
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please select again.")

if __name__ == "__main__":
    main()

