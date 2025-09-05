class Queue:

    #DECLARE QueueArray : Array[0:99] Of INTEGER
    #DECLARE HeadPointer : INTEGER
    #DECLARE TailPointer : INTEGER
    def __init__(self, QueueArrayP, HeadPointerP, TailPointerP):
        self.QueueArray = QueueArrayP
        self.Headpointer = HeadPointerP
        self.Tailpointer = TailPointerP

array = [-1]*100
TheQueue = Queue(array , -1, 0)

def Enqueue(AQueue , TheData):
    if AQueue.Headpointer == -1:
        AQueue.QueueArray[AQueue.Tailpointer] = TheData
        AQueue.Headpointer = 0
        AQueue.Tailpointer = AQueue.Tailpointer + 1
        return 1
    else:
        if AQueue.Tailpointer > 99:
            return -1
        else:
            AQueue.QueueArray[AQueue.Tailpointer] = TheData
            AQueue.Tailpointer = AQueue.Tailpointer + 1
            return 1
        
def ReturnAllData():
    global TheQueue

    string = ""
    index = TheQueue.Headpointer
    while index != TheQueue.Tailpointer:
        string = string+" "+str(TheQueue.QueueArray[index])
        index = index + 1
    return string

def Dequeue():
    global TheQueue

    if TheQueue.Headpointer == -1:
        return -1
    else:
        data = TheQueue.QueueArray[TheQueue.Headpointer]
        TheQueue.Headpointer =TheQueue.Headpointer + 1
        if TheQueue.Headpointer == TheQueue.Tailpointer:
            TheQueue.Headpointer = -1
            TheQueue.Tailpointer = 0
        return data
    

for count in range(10):
    value = -1
    while value < 0:
        value = int(input("Enter a positive number:"))
    result = Enqueue(TheQueue,value)
    if result == -1:
        print("Value not added")
    else:
        print("Value Added Succesfully")

answer = ReturnAllData()
print(answer)

x = Dequeue() #1st Dequeue
if x== -1:  
    print("Queue is Empty")
else:
    print(x)

x = Dequeue()  #2nd Dequeue
if x== -1:
    print("Queue is Empty")
else:
    print(x)
    
print(ReturnAllData())