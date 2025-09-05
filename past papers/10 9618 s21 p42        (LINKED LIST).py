#q1  Linked List

#a
class node():
    #PUBLIC Data : Integer
    #PUBLIC nextNode : Integer
    def __init__(self, DataP, nextnodeP):
        self.Data = DataP
        self.nextNode = nextnodeP


#b 
#DECLARE linkedList : ARRAY [0:9] OF node
linkedList = [node(1,1),node(5,4),node(6,7),node(7,-1),node(2,2),node(0,6),node(0,8),node(56,3),node(0,9),node(0,-1)]
startPointer = 0
emptyList=5

#d (i)

def addNode(currentPointer):    #unordered linkedlist insertion
    global emptyList
    global linkedList

    data = int(input("Enter an integer to add:"))
    if emptyList <0 or emptyList> 9:
        return False
    else:
        freelist = emptyList
        emptyList = linkedList[emptyList].nextNode
        newnode = node(data, -1)

        linkedList[freelist] = newnode
        previouspointer = 0
        while currentPointer != -1:
            previouspointer = currentPointer
            currentPointer = linkedList[currentPointer].nextNode
        
        linkedList[previouspointer] = freelist
        return True

def deleteNode():
    global linkedList
    global emptyList
    global startPointer
    
    currentpointer = startPointer
    Datatoremove = int(input('enter data to remove :    '))

    previouspointer = 0
    while currentpointer != -1 and linkedList[currentpointer].Data != Datatoremove:
         previouspointer = currentpointer
         currentpointer = linkedList[currentpointer].nextNode

        
    #First condition check it exists or not
    if currentpointer == -1:
        return False
    else:
        if startPointer == currentpointer:
            startPointer = linkedList[startPointer].nextNode
        else:
            linkedList[previouspointer].nextNode = linkedList[currentpointer].nextNode
        
        linkedList[currentpointer].Data = 0
        linkedList[currentpointer].nextNode = emptyList
        emptyList = currentpointer
        return True
    
    
def outputNodes():
    global startPointer
    global linkedList

    currentnode = startPointer
    while currentnode != -1:
        output = linkedList[currentnode].Data
        currentnode = linkedList[currentnode].nextNode
        print(output)

def Finditem(currentPointer, searchvalue):
    global linkedList
    
    while currentPointer != -1:
        if linkedList[currentPointer].Data == searchvalue:
            return currentPointer
        else:
            currentPointer = linkedList[currentPointer].nextNode
    
    return currentPointer
        
#test = Finditem(startPointer,7)
#print(test)

def orderedInsertions():
    global startPointer
    global linkedList
    global emptyList

    currentpointer = startPointer
    data = int(input('enter data to insert :    '))
    if emptyList <0 or emptyList >9:
        return False
    else:
        freelist = emptyList
        emptyList - linkedList[emptyList].nextNode

        newNode = node(data, -1)
        linkedList[freelist] = newNode

        while currentpointer != -1 and data > linkedList[currentpointer].Data:
            previouspointer = currentpointer
            currentpointer = linkedList[currentpointer].nextNode
        
        if currentpointer == startPointer:
            linkedList[freelist].nextNode = startPointer
            startPointer = freelist
        else:
            linkedList[freelist].nextNode = linkedList[previouspointer]
            linkedList[previouspointer].nextNode = freelist
        
        return True