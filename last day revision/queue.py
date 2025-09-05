limit = 5
queue = [None]*limit
tailpointer = 0 # pointing to first free space
headpointer = -1 # pointing to nothing(-1) if no data or points to first element in queue
def enqueue():
    global queue, tailpointer ,headpointer, limit

    if tailpointer != limit:
        data = input('enter data to insert :')
        queue[tailpointer] = data
        tailpointer +=1
        if headpointer == -1:
            headpointer = 0
    else:
        print("queue is full")


def dequeue():
    global queue, tailpointer ,headpointer, limit
    if headpointer == -1:
        print('No data queue empty')
    else:
        print(queue[headpointer])
        queue[headpointer] = None  #making that place empty bcz its gone now
        headpointer +=1
        if headpointer == tailpointer: #if queue became empty then initialize its pointers
            headpointer = -1
            tailpointer = 0
        

 


'''CIRCULAR QUEUE'''
#now a new variable will be there which is size of queue
#data will be entered till all places filled
#data will go from left to righht and then check if the index is empty in start
#if yes then add data there by taking rear pointer there else dont add

size = 0
Front = -1 # points to first data or -1 whe no data is there
Rear = 0 #pointing to free space
CircularQueue = [None] * 5
MaxLength = 5

def CircleEnqueue():
    global CircularQueue, Rear, Front, MaxLength, size

    if size ==MaxLength:
        print('Queue is full')
    else:
        data = input("enter data: ")
        CircularQueue[Rear] = data
        Rear +=1
        size +=1
        if Rear == MaxLength:
            Rear = 0
        if Front == -1:
            Front = 0

def CircleDequeue():
    global CircularQueue, Rear, Front, MaxLength, size

    if size == 0:
        print("Queue empty")
    else:
        print(CircularQueue[Front])
        CircularQueue[Front] = None
        Front+=1
        size -=1

        if Front == MaxLength:
            Front= 0
        if size == 0:
            Front = -1
            Rear = 0
        

CircleEnqueue()
CircleEnqueue()
CircleEnqueue()
CircleEnqueue()
CircleEnqueue()

print(CircularQueue)
CircleDequeue()
CircleDequeue()
CircleDequeue()
CircleDequeue()
CircleDequeue()
CircleDequeue()
print(CircularQueue)
