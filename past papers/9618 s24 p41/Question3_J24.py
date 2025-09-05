global QueueHead
global QueueTail
global QueueData
QueueData = [None] * 20 #INTEGER
QueueHead = -1 #INTEGER
QueueTail = -1 #INTEGER



def Enqueue(data):
    global QueueHead
    global QueueTail
    global QueueData

    if QueueTail == 19:
        return False
    else:
        QueueTail = QueueTail +1
        QueueData[QueueTail] = data
        if QueueHead == -1:
            QueueHead = 0
        return True
    
def Dequeue():
    global QueueHead
    global QueueTail
    global QueueData

    if QueueHead == -1 or QueueHead == 20 or QueueHead > QueueTail:
        return False
    else:
        item = QueueData[QueueHead]
        QueueHead = QueueHead +1
        return item 
    
def StoreItems():
    global QueueData
    global QueueTail
    global QueueHead


    invalidcount = 0
    for number in range(10):    
        while True:
            sevendigit = input('enter a 7 digit number: ')
            if len(sevendigit) == 7:
                Total = int(sevendigit[0]) + (int(sevendigit[1])*3) + int(sevendigit[2]) +(int(sevendigit[3])*3) + int(sevendigit[4])+(int(sevendigit[5])*3)
                Total = int(Total / 10)

                break
            else:
                invalidcount = invalidcount +1  #invalid input length
       
        string = str(sevendigit[0:6])
        if (sevendigit[6] == "X" and Total == 10) or (sevendigit[6].isdigit() and Total == int(sevendigit[6])):
            result = Enqueue(string)
            if result == True:
                print('added successfully')
            else:
                print("unsuccesful")
        else:
            invalidcount += 1  #invalid baracode
    print("invalid inputs :", invalidcount)


StoreItems()
result = Dequeue()
if result == False:
    print('empty')
else:
    print(result)