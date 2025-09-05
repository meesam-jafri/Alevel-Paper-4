#DECLARE QueueArray: Array[0:10] OF STRING
#DECLARE HeadPointer : INTEGER
#DECLARE TailPointer : INTEGER
#DECLARE NumberOfItems : INTEGER
QueueArray=[0]*10
HeadPointer = 0
TailPointer = 0
NumberOfItems = 0

def Enqueue(NumberItems, DataToAdd):
    global QueueArray
    global HeadPointer
    global TailPointer
    global NumberOfItems

    if NumberItems >= 10:
        return False
    else:
        QueueArray[TailPointer] = DataToAdd
        if TailPointer > 9:
            TailPointer = 0
        else:
            TailPointer = TailPointer +1            
        NumberOfItems = NumberItems+1
        return True

def Dequeue():
    global NumberOfItems
    global HeadPointer
    global QueueArray
    
    if NumberOfItems == 0:
        return False
    else:
        data = QueueArray[HeadPointer]
        HeadPointer = HeadPointer+1
        if HeadPointer > 9:
            HeadPointer = 0

        NumberOfItems = NumberOfItems -1
        return data

for count in range(11):
    x = input('Enter a string value : ')
    result = Enqueue(NumberOfItems,x)
    if result ==True:
        print('Value stored successfully')
    else:
        print('Value not stored')

print(Dequeue())
print(Dequeue())
