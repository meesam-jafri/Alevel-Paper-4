#q3
#(a)

#Declare Queue : Array[0:99] OF INTEGER
global Queue
global HeadPointer
global TailPointer

Queue = [0]*100
TailPointer = 0
HeadPointer = -1

#b
def Enqueue(data):
    global Queue
    global HeadPointer
    global TailPointer

    if TailPointer<100:
        Queue[TailPointer] = data
        TailPointer +=1
        if HeadPointer == -1:
            HeadPointer = 0
        return True
    return False

#c
def Dequeue():
    global Queue
    global HeadPointer
    global TailPointer
    if HeadPointer == -1:
        print("queue is empty")
    else:
        item = Queue[HeadPointer]
        HeadPointer += 1
        return item

    if HeadPointer == TailPointer:
        HeadPointer = -1
        TailPointer = 0

for number in range(1,21):
    x = Enqueue(number)
if x == False:
    print("unnsucceslful")
else: 
    print('success')

print (Queue)