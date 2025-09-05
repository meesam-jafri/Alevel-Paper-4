# Initialize queue parameters
limit = 5
queue = [None] * limit
head = 0
tail = -1
size = 0

def enqueue(name):
    global tail, size
    if size == limit:
        print("Queue is full. Cannot enqueue.")
    else:
        if tail ==limit -1:
            tail = 0
        else:
            tail = tail + 1
        queue[tail] = name
        global head  # Make sure head is set properly for the first element
        if size == 0:
            head = tail
        size += 1
        print(f"{name} added to the queue.")

def dequeue():
    global head, size
    if size == 0:
        print("Queue is empty. Cannot dequeue.")
    else:
        name = queue[head]
        head = (head + 1) % limit
        size -= 1
        if size == 0:  # Queue becomes empty
            head = 0
            tail = -1
        print(f"{name} removed from the queue.")
        return name

def display():
    if size == 0:
        print("Queue is empty.")
    else:
        print("Current queue:")
        for i in range(size):
            print(queue[(head + i) % limit], end=" ")
        print()

def main():
    while True:
        print("\nMenu:")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Display")
        print("4. Exit")
        
        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter a name to enqueue: ")
            enqueue(name)
        elif choice == '2':
            dequeue()
        elif choice == '3':
            display()
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
