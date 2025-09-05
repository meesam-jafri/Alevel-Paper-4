class node():
    def __init__(self, dataP, nextnodeP):
        #PUBLIC data : INTEGER
        #PUBLIC nextNode : INTEGER
        self.data = dataP 
        self.nextNode = nextnodeP

#DECLARE linkedList : ARRAY[0:9] OF node
linkedList = [node(1,1),node(5,4),node(6,7),node(7,-1),node(2,2),node(0,6),node(0,8),node(56,3),node(0,9),node(0,-1)]
startPointer = 0
emptyList=5

def outputnode(array , startpointer):
    currentpointer = startpointer
    while currentpointer != -1:
        print(linkedList[currentpointer].data)
        currentpointer = linkedList[currentpointer].nextNode

def Addnode(linkedList, startPointer, emptyList):

    newdata = int(input("enter a number"))
    if emptyList == -1:
        return False
    else: 
        linkedList[emptyList].data = newdata
        linkedList[emptyList].nextNode = -1
        temp = emptyList
        emptyList = linkedList[emptyList].nextNode

        currentpointer = startPointer

        while currentpointer != -1:
            previouspointer = currentpointer            
            currentpointer = linkedList[currentpointer].nextNode
        linkedList[previouspointer].nextNode = temp
        return True
